"""
opencivil/nachweis/querkraft_ohne_buegel.py -- Querkraft ohne Querkraftbewehrung.

VERANTWORTUNG:
Der Querkraftnachweis einer Platte ohne Buegel (:class:`QuerkraftOhneBuegel`),
samt der Kurve seines Widerstands ueber dem Moment. Was er mit dem Ansatz mit
Buegeln teilt, steht in :mod:`opencivil.nachweis.querkraft`.

OHNE BUEGEL::

    V_Rd = k_d * tau_cd * d_v                                   (35)

    k_d   = 1 / (1 + eps_v * d * k_g)                           (36)
    k_g   = max[1.20; 48 / (16 + D_max * min[1.0; (60/f_ck)^2])]   (37)
    m_Dd  = -N_Ed * h / 6               Dekompressionsmoment, Zug positiv
    eps_v = f_yd * (m_Ed - m_Dd) / (E_s * (m_Rd(N_Ed) - m_Dd))  (39)

    d_v = d - e,  falls  e > d/6        e: groesstes Mass der Einlage
    d_v = d       sonst

Die Nummern sind die der Gleichungen in SIA 262:2025, 4.3.3.2; die Einlage
regelt 4.3.3.2.9, das Dekompressionsmoment 4.3.3.2.6. Dass ``h/6`` dazu
gehoert, sagt die Norm nicht -- es ist der Rand eines Rechtecks, der unter
``N_Ed`` und ``m_Dd`` spannungsfrei wird.

DIE NORMALKRAFT ZAEHLT MIT VORZEICHEN:
Druck hebt das Dekompressionsmoment, Zug macht es negativ: der Querschnitt
ist dann schon ohne Moment gerissen, und die Dehnung waechst. SIA 262:2025,
4.3.3.2.6 will den Zug bei m_Rd und bei m_Dd beruecksichtigt haben. Bis
2026-11-14 zaehlte hier nur Druck, ueber ``min(N_Ed; 0)``; noch frueher
setzte ein Sonderfall bei Zug ``V_Rd = 0``.

EINHEITEN:
Die Formeln der Norm sind dimensionell inhomogen -- ``d`` und ``D_max`` gehen
in Millimeter ein, ``f_ck`` in N/mm^2. ``k_g`` laeuft deshalb ueber
:func:`opencivil.core.einheiten.empirisch`, das diese Voraussetzung erzwingt;
``k_d`` rechnet ``d`` in Millimeter um, und die Herleitung sagt es dazu.
``V_Rd`` ergibt sich in N/mm, also kN/m -- eine Querkraft je Laufmeter.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Mapping, Optional, Sequence, Tuple

from opencivil.core.berechnung import Befundbezug, Eingabebezug, Eingaben
from opencivil.core.nachweis import Vergleich
from opencivil.core.einheiten import EINHEITSLOS, KNM, MM, N_PRO_MM2, Groesse, empirisch
from opencivil.core.protokoll import Kurz, Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.wert import Wert
from opencivil.nachweis.biegung_normalkraft import MNBefund, protokoll_widerstand
from opencivil.nachweis.querkraft import (
    Querkraft, Querkraftergebnis, Querkraftfall, _ohne_zugbewehrung, _hoch, protokoll_hoehen,
    statische_hoehen, zugposten,
)
from opencivil.nachweis.rechenwahl import stahlbezuege, staehle
from opencivil.querschnitt.platte import Richtung
from opencivil.querschnitt.zugseite import UM_Y, Zugseite

#: Unterer Riegel fuer den Beiwert der Gesteinskoernung -- er steht in der
#: Gleichung selbst.
K_G_MINDEST = 1.20

#: Vielfaches der Fliessdehnung, sobald ``m_Ed`` den Widerstand ueberschreitet.
#: ``eps_v = PLASTISCH * f_yd / E_s`` -- fest, nicht vom Moment abhaengig. Die
#: Norm setzt den Wert, wo plastische Verformungen der Biegebewehrung nicht
#: auszuschliessen sind (:data:`REFERENZ_PLASTISCH`).
PLASTISCH = 1.5

#: Wo die Gleichungen stehen, je eine Stelle.
REFERENZ = "SIA 262:2025, 4.3.3.2.1, (35)"
REFERENZ_K_D = "SIA 262:2025, 4.3.3.2.1, (36)"
REFERENZ_K_G = "SIA 262:2025, 4.3.3.2.1, (37)"
REFERENZ_DEHNUNG = "SIA 262:2025, 4.3.3.2.2, (39); 4.3.3.2.6"
REFERENZ_PLASTISCH = "SIA 262:2025, 4.3.3.2.3, (41)"
REFERENZ_DEKOMPRESSION = "SIA 262:2025, 4.3.3.2.6"

#: Was eps_v ist: die Dehnung, mit der die Norm den Widerstand bemisst.
DEHNUNG = T("Nominelle Dehnung der Zugbewehrung")

#: Die Seite des Widerstands im Notizbuch -- Ansatz und Rechnung stehen darauf.
OHNE_BUEGEL = T("Querkraftwiderstand ohne Querkraftbewehrung")

#: Stuetzstellen der M_Ed-v_Rd-Kurve.
KURVENPUNKTE = 50

#: Wie weit die Kurve ueber ``m_Rd`` hinaus gezeichnet wird, in Nm.
KURVENZUGABE = 20e3

#: Abstand der beiden Stellen, zwischen denen der Sprung bei ``m_Rd`` liegt,
#: in Nm. Nur damit der Absatz senkrecht gezeichnet wird -- 1 mNm.
SPRUNGSCHRITT = 1e-3


@dataclass(frozen=True)
class Kurvenbeiwerte:
    """
    Was ausser Moment und Normalkraft in den Widerstand eingeht.

    Alles in SI-Basis. Gebaut von :meth:`QuerkraftOhneBuegel.kurvenbeiwerte`;
    damit rechnen je Zugseite (:meth:`widerstand`) die Faelle, die Kurve zu
    jeder eingestellten Normalkraft und die Kennzahlen der Platte -- ohne dass
    einer, auch nicht die Oberflaeche, die Formel ein zweites Mal enthaelt.
    """

    h: float
    statische_hoehen: Mapping[Zugseite, float]
    """
    Je Zugseite die statische Hoehe der gezogenen Bewehrung
    (:func:`~opencivil.nachweis.querkraft.statische_hoehen`). Fehlt eine
    Seite, liegt auf ihr keine Bewehrung.
    """

    einlage: float
    """Das groesste Mass der Einlage, Breite oder Hoehe."""

    tau_cd: float
    zugstahl: Mapping[Zugseite, Tuple[float, float]]
    """
    Je Zugseite ``(f_yd, E_s)`` des Stahls, der dort liegt -- unten und oben
    duerfen verschiedene Staehle liegen. Fehlt eine Seite, liegt auf ihr
    keine Bewehrung.
    """

    k_g: float

    def hoehen(self, seite: Zugseite) -> Optional[Tuple[float, float]]:
        """``(d, d_v)`` fuer diese Zugseite -- ``None`` ohne Zugbewehrung."""
        d = self.statische_hoehen.get(seite)
        if d is None:
            return None
        return d, wirksame_hoehe(d, self.einlage)

    def widerstand(self, seite: Zugseite, *, M_Ed: float, N_Ed: float,
                   m_Rd: float) -> Widerstandspunkt:
        """
        Der Widerstand der Zugseite ``seite`` bei diesem Moment und
        dieser Normalkraft (:func:`widerstand`) -- fuer die Faelle, die Kurve
        und die Kennzahlen der Platte dieselbe Rechnung. Nur fuer eine Seite
        mit Zugbewehrung (:meth:`hoehen`).
        """
        d, d_v = self.hoehen(seite)
        f_yd, E_s = self.zugstahl[seite]
        return widerstand(M_Ed=M_Ed, N_Ed=N_Ed, h=self.h, d=d, d_v=d_v, tau_cd=self.tau_cd,
                          f_yd=f_yd, E_s=E_s, k_g=self.k_g, m_Rd=m_Rd)


def wirksame_hoehe(d: float, einlage: float) -> float:
    """
    ``d_v``: ``d``, um die Einlage vermindert, sobald ihr groesstes Mass ``d/6``
    uebersteigt -- sonst ``d`` (SIA 262:2025, 4.3.3.2.9). Eine obere Grenze
    gibt es nicht: reicht die Einlage ueber ``d``, wird ``d_v`` null oder
    negativ, und ohne Buegel bleibt kein Widerstand (:func:`widerstand`).

    Bis 2026-11-14 zaehlte die Einlage erst ab ``h/6`` und nur bis ``d`` --
    zwischen ``d/6`` und ``h/6`` und ab ``d`` blieb sie unbeachtet.
    """
    return d - einlage if einlage > d / 6.0 else d


@dataclass(frozen=True)
class Widerstandspunkt:
    """
    Was bei einem bestimmten Moment noch an Querkraft aufnehmbar ist.

    Ein einzelner Punkt der Rechnung -- der Nachweis braucht ihn fuer seine
    Faelle, die Kurve fuer ihre fuenfzig Stuetzstellen. Beide ueber dieselbe
    Funktion, sonst zeigte das Diagramm etwas anderes als der Nachweis.
    """

    m_Dd: float
    eps_v: float
    k_d: float
    v_Rd: float
    """in N/m."""

    plastisch: bool = False
    """``m_Ed`` liegt ueber dem Momentenwiderstand; die Bewehrung fliesst."""

    grund: str = ""
    """Gesetzt, wenn sich kein Widerstand bestimmen liess."""


def widerstand(
    *, M_Ed: float, N_Ed: float, h: float, d: float, d_v: float,
    tau_cd: float, f_yd: float, E_s: float, k_g: float, m_Rd: float,
) -> Widerstandspunkt:
    """
    Der Querkraftwiderstand bei diesem Moment und dieser Normalkraft.

    Alles in SI-Basis; ``tau_cd`` in Pa, ``m_Rd`` in Nm, Rueckgabe in N/m.

    DREI AESTE:

    * ``|m_Ed| <= m_Dd`` -- der Querschnitt bleibt ungerissen, ``eps_v = 0``
      und ``k_d`` damit am groessten. Unter Zug ist ``m_Dd`` negativ, und
      diesen Ast gibt es nicht.
    * ``|m_Ed| <= m_Rd`` -- der Regelfall der Norm.
    * ``|m_Ed| >  m_Rd`` -- die Bewehrung fliesst. Die Dehnung folgt dann nicht
      mehr dem Moment, sondern ist **fest**: ``eps_v = 1.5 * f_yd/E_s``. Der
      Widerstand faellt an dieser Stelle sprunghaft und bleibt danach
      unveraendert -- in der Kurve eine Waagrechte.

    Ist ``d_v`` null oder negativ, nimmt die Einlage die ganze Hoehe: kein
    Widerstand.
    """
    # Ohne Normalkraft null -- nicht -0, das als «-0.0 kNm» dastuende.
    m_Dd = -N_Ed * h / 6.0 if N_Ed else 0.0
    if d_v <= 0.0:
        return Widerstandspunkt(
            m_Dd=m_Dd, eps_v=0.0, k_d=0.0, v_Rd=0.0,
            grund=(T("d_v = {d_v:.1f} mm ≤ 0 – die Einlage reicht über die ganze statische Höhe →"
                     " ohne Bügel kein Querkraftwiderstand.", d_v=d_v * 1000.0)))
    zaehler = abs(M_Ed) - m_Dd
    nenner = m_Rd - m_Dd
    plastisch = False

    if zaehler <= 0.0:
        eps_v = 0.0
    elif nenner <= 0.0:
        return Widerstandspunkt(
            m_Dd=m_Dd, eps_v=0.0, k_d=0.0, v_Rd=0.0,
            grund=T("m_Rd(N_Ed) = {m_Rd:.1f} kNm ≤ m_Dd = {m_Dd:.1f} kNm → V_Rd nicht "
                    "bestimmbar.", m_Rd=m_Rd / 1e3, m_Dd=m_Dd / 1e3))
    elif abs(M_Ed) > m_Rd:
        eps_v = PLASTISCH * f_yd / E_s
        plastisch = True
    else:
        eps_v = f_yd * zaehler / (E_s * nenner)

    # k_d ist empirisch: d geht in Millimeter ein.
    k_d = 1.0 / (1.0 + eps_v * (d * 1e3) * k_g)
    return Widerstandspunkt(
        m_Dd=m_Dd, eps_v=eps_v, k_d=k_d,
        v_Rd=k_d * (tau_cd / 1e6) * (d_v * 1e3) * 1e3,   # N/m
        plastisch=plastisch)


def beiwert_k_g(p: Protokoll, basis: str, D_max: Wert, f_ck: Wert) -> Wert:
    """
    Der Beiwert der Gesteinskoernung, samt seiner Zeile in der Herleitung --
    fuer den Querkraftnachweis und die Kennzahlen der Platte, eine Formel.
    Empirisch: ``D_max`` in mm, ``f_ck`` in N/mm^2.
    """
    k_g = empirisch(
        lambda D_max, f_ck: max(
            K_G_MINDEST, 48.0 / (16.0 + D_max * min(1.0, (60.0 / f_ck) ** 2))),
        ergebnis=EINHEITSLOS,
        D_max=(D_max.groesse, MM),
        f_ck=(f_ck.groesse, N_PRO_MM2),
    )
    beiwert = Zwischenwerte(basis).zahl("k_g", "k_g", k_g.wert.si)
    p.formel(
        beiwert,
        rf"\max\left[{K_G_MINDEST:.2f};\ \frac{{48}}{{16 + @D_max \cdot "
        r"\min\left[1.0;\ \left(\frac{60}{@f_ck}\right)^{2}\right]}\right]",
        {"D_max": D_max, "f_ck": f_ck}, empirisch=k_g.einheiten,
        titel=T("Beiwert der Gesteinskörnung"), referenz=REFERENZ_K_G)
    return beiwert


# ===========================================================================
# Herleitung -- fuer den Nachweis und die Kennzahlen der Platte dieselbe
# ===========================================================================


def tau_cd_wert(werte: Zwischenwerte, e: Eingaben) -> Wert:
    """
    tau_cd fuer die Herleitung, mit vier Stellen: in der Baustofftabelle steht
    es auf zwei (1.1), und mit so wenigen ginge die Nachrechnung um ein halbes
    Prozent daneben. Fuer den Nachweis und die Kennzahlen.
    """
    tau = e["tau_cd"]
    return werte.wert("tau_cd", tau.symbol, tau.groesse, 4)


def protokoll_ohne_buegel(p: Protokoll, werte: Zwischenwerte, widerstand: Wert, *,
                          k_d: float, eps_v: Wert, d: Wert, d_v: Wert, k_g: Wert,
                          tau_cd: Wert, titel: str = T("Querkraftwiderstand"),
                          zeichen: str = "", je_meter: bool = False) -> None:
    """
    Der Widerstand ohne Buegel aus der Dehnung ``eps_v``, die schon dasteht:
    ``k_d`` und ``V_Rd = k_d · tau_cd · d_v``. ``widerstand`` ist der Wert,
    der dabei herauskommt, mit seinem Zeichen. ``je_meter``: das Zeichen ist
    v_Rd, je Meter Breite -- im Notizbuch eine eigene Seite, denn je Seite gilt
    ein Zeichen.
    """
    beiwert = werte.zahl(*_hoch("k_d", "k_d", zeichen), k_d, stellen=4)
    p.formel(beiwert, r"\frac{1}{1 + @eps_v \cdot @d \cdot @k_g}",
             {"eps_v": eps_v, "d": d, "k_g": k_g}, empirisch={"d": MM},
             titel=T("Beiwert für den Querkraftwiderstand"), referenz=REFERENZ_K_D,
             kurz=Kurz.EINSETZEN)
    p.formel(widerstand, r"@k_d \cdot @tau_cd \cdot @d_v",
             {"k_d": beiwert, "tau_cd": tau_cd, "d_v": d_v},
             titel=titel, referenz=REFERENZ,
             name="Querkraftwiderstand je Meter Breite" if je_meter else OHNE_BUEGEL,
             kurz=Kurz.ZEILE)


@dataclass
class BefundOhneBuegel:
    """
    Was der Nachweis ohne Buegel festhaelt: je Fall die Zwischenwerte, dazu
    die geloesten Eingaenge des Ansatzes. Daraus zeichnet sich die Kurve
    ueber dem Moment, ohne dass die Oberflaeche die Formel ein zweites Mal
    enthaelt. Steht nach dem Lauf in der Loesung, nicht am Nachweis.
    """

    beiwerte: Kurvenbeiwerte
    """Die geloesten Eingaenge -- fuer :meth:`kurve`."""

    mn: MNBefund
    """Der Befund des M-N-Nachweises oder seiner Bemessungslinie: aus seiner Linie kommt ``m_Rd(N_Ed)`` der Kurve."""

    ergebnisse: List["ErgebnisOhneBuegel"] = field(default_factory=list)

    def kurve(self, N_Ed: float) -> dict:
        """
        Der Querkraftwiderstand ueber dem Moment, bei festgehaltener Normalkraft.

        **Ein** Diagramm je Tragrichtung, mit vorzeichenbehafteter Waagrechten:
        rechts das positive Moment (Zug unten), links das negative (Zug oben).
        Frueher waren das zwei Bilder; nebeneinander liessen sie sich schlecht
        vergleichen, obwohl sie dieselbe Platte beschreiben.

        Die beiden Aeste sind getrennte Linienzuege und treffen sich bei
        ``M_Ed = 0`` nicht unbedingt: sie haben verschiedene statische Hoehen,
        also auch verschiedene Widerstaende bei verschiedwindendem Moment. Das
        ist kein Zeichenfehler, sondern die Platte.

        Je Ast fuenfzig Stuetzstellen von null bis ``m_Rd + 20 kNm``. Der
        Bereich jenseits von ``m_Rd`` ist der eigentliche Zweck: dort faellt der
        Widerstand, weil die Bewehrung fliesst (siehe :func:`widerstand`).

        Gerechnet wird mit derselben Funktion wie im Nachweis. Die Kurve kann
        also nicht etwas anderes zeigen als die Punkte, die darauf liegen.

        :param N_Ed: eingestellte Normalkraft in N, Zug positiv.
        """
        return {"N_Ed": N_Ed, "aeste": [ast for ast in (self._ast(N_Ed, s) for s in UM_Y) if ast]}

    def _ast(self, N_Ed: float, seite: Zugseite) -> Optional[dict]:
        """
        Ein Ast der Kurve. ``None``, wenn es ihn nicht gibt.

        Es gibt ihn nicht, wenn auf der gezogenen Seite keine Bewehrung liegt
        oder die Normalkraft ausserhalb der Resistenzlinie faellt -- in beiden
        Faellen waere jeder gezeichnete Widerstand erfunden.
        """
        hoehen = self.beiwerte.hoehen(seite)
        if hoehen is None:
            return None
        m_Rd = self.mn.moment_bei(N_Ed, positiv=seite.positiv)
        if not m_Rd or m_Rd <= 0.0:
            return None

        d, d_v = hoehen
        bis = m_Rd + KURVENZUGABE

        # Die fuenfzig Stellen liegen gleichmaessig, treffen ``m_Rd`` aber nur
        # zufaellig. Beide Seiten des Sprungs kommen darum eigens dazu: sonst
        # zeigte die Marke «v_Rd bei M_Ed = m_Rd» den Wert des Nachbarpunkts,
        # und der Absatz waere schraeg statt senkrecht.
        stellen = sorted(
            {bis * i / (KURVENPUNKTE - 1) for i in range(KURVENPUNKTE)}
            | {m_Rd, m_Rd + SPRUNGSCHRITT})

        vz = seite.vorzeichen
        punkte = []
        for M_Ed in stellen:
            p = self.beiwerte.widerstand(seite, M_Ed=M_Ed, N_Ed=N_Ed, m_Rd=m_Rd)
            punkte.append((vz * M_Ed, p.v_Rd, p.plastisch))

        return {"punkte": punkte, "m_Rd": vz * m_Rd, "d": d, "d_v": d_v, "seite": seite.value}


@dataclass
class ErgebnisOhneBuegel(Querkraftergebnis):
    """Alle Zwischenwerte eines Falls ohne Buegel, damit die Herleitung vollstaendig ist."""

    d_v: float = 0.0
    k_d: float = 0.0
    eps_v: float = 0.0
    m_Dd: float = 0.0
    m_Rd: float = 0.0
    """Momentenwiderstand bei der wirkenden Normalkraft, in Nm."""

    plastisch: bool = False
    """``m_Ed`` liegt ueber dem Momentenwiderstand -- siehe :func:`widerstand`."""


class QuerkraftOhneBuegel(Querkraft):
    """Der Querkraftnachweis einer Platte ohne Buegel -- siehe Dateikopf."""

    REFERENZ = REFERENZ

    def __init__(self, querschnitt, faelle: Sequence[Querkraftfall], richtung: Richtung,
                 mn_nachweis) -> None:
        self.mn = mn_nachweis
        """
        Der M-N-Nachweis derselben Richtung, fuer die Herleitung von
        ``m_Rd(N_Ed)``: die Zahl kommt als Eingang aus dem Graphen, die
        Interpolation dahinter aber liegt in dessen Befund
        (:class:`~opencivil.nachweis.biegung_normalkraft.MNBefund`). Sie hier
        nachzubauen hiesse, dieselbe Rechnung ein zweites Mal zu schreiben.
        """
        super().__init__(querschnitt, faelle, richtung)

    def _ansatzbezuege(self) -> List[Eingabebezug]:
        # Die Dehnung eps_v rechnet mit dem Stahl der gezogenen Seite --
        # unten und oben duerfen verschiedene liegen, also je Stahl.
        return [
            Eingabebezug("D_max", self.querschnitt.id_von("D_max")),
            Eingabebezug("einlagenhoehe", self.querschnitt.id_von("einlagenhoehe")),
            Eingabebezug("f_ck", self.querschnitt.beton.id_von("f_ck")),
            Eingabebezug("tau_cd", self.querschnitt.beton.id_von("tau_cd")),
        ] + stahlbezuege(self.posten, ("f_yd", "E_s"))

    def _fallbezuege(self) -> List[Eingabebezug]:
        # Der Momentenwiderstand bei der wirkenden Normalkraft kommt aus dem
        # M-N-Nachweis -- je Fall einer. Als Eingang statt als mitgegebene Zahl,
        # damit die Abhaengigkeit im Graphen steht und die Rueckverfolgung sie
        # zeigt. Mit Buegeln geht er nicht ein; ihn trotzdem anzufordern
        # haenge eine Interpolation in die Herleitung, die dort nichts erklaert.
        return [Eingabebezug(f"m_Rd_{f.kennung}", self.mn.d_m_rd[f.name].id)
                for f in self.faelle]

    def _befunde(self) -> List[Befundbezug]:
        # m_Rd(N_Ed) kommt samt Herleitung aus dem M-N-Nachweis.
        return [Befundbezug("mn", self.mn.id)]

    # -- Was Fall und Kennzahl teilen ------------------------------------------

    def zugstahl(self, e: Eingaben, seite: Zugseite) -> Tuple[Wert, Wert]:
        """
        ``f_yd`` und ``E_s`` des Stahls der gezogenen Seite -- unten und oben
        duerfen verschiedene liegen, eine Seite hat nur einen.
        """
        stahl = zugposten(self.posten, seite)[0].lage.stahl
        return e[stahl.eingabename("f_yd")], e[stahl.eingabename("E_s")]

    def kurvenbeiwerte(self, e: Eingaben, k_g: float) -> Kurvenbeiwerte:
        """
        Die geloesten Eingaenge des Ansatzes, ``k_g`` aus :func:`beiwert_k_g`
        -- fuer die Faelle, die Kurve und die Kennzahlen der Platte dieselben;
        auch ``d_v`` entsteht darum an einer Stelle (:meth:`Kurvenbeiwerte.hoehen`).
        """
        hoehen = statische_hoehen(e, self.posten)
        zugstahl = {}
        for seite in hoehen:
            f_yd, E_s = self.zugstahl(e, seite)
            zugstahl[seite] = (f_yd.groesse.si, E_s.groesse.si)
        return Kurvenbeiwerte(h=e.g("h").si, statische_hoehen=hoehen,
                              einlage=e.g("einlagenhoehe").si, tau_cd=e.g("tau_cd").si,
                              zugstahl=zugstahl, k_g=k_g)

    # -- Rechnen ------------------------------------------------------------

    def pruefe(self, e: Eingaben, p: Protokoll):
        m_rd = {f.name: abs(e.g(f"m_Rd_{f.kennung}").si) for f in self.faelle}

        self._protokoll_ansatz(p, e)

        beiwert = beiwert_k_g(p, self.id, e["D_max"], e["f_ck"])
        beiwerte = self.kurvenbeiwerte(e, beiwert.groesse.si)
        mn = e.befund("mn")
        befund = BefundOhneBuegel(beiwerte=beiwerte, mn=mn)

        def ein_teil(fall: Querkraftfall) -> ErgebnisOhneBuegel:
            erg = self._einen_fall(fall, beiwerte, m_rd[fall.name])
            self._protokoll_fall(p, e, erg, beiwert, mn)
            return erg

        return self.je_teil(p, self.faelle, ein_teil, befund=befund)

    def _einen_fall(self, fall: Querkraftfall, w: Kurvenbeiwerte,
                    m_Rd: float) -> ErgebnisOhneBuegel:
        erg = ErgebnisOhneBuegel(fall=fall)
        M_Ed, N_Ed = fall.M_Ed.si, fall.N_Ed.si
        erg.m_Rd = m_Rd

        # Ohne Bewehrung auf der gezogenen Seite gibt es kein d -- und ohne d
        # keinen Querkraftwiderstand. Frueher wurde hier die gedrueckte Seite
        # herangezogen und lieferte eine Zahl, die keine statische Hoehe ist.
        seite = Zugseite.aus_moment(M_Ed)
        erg.zugposten = tuple(zugposten(self.posten, seite))
        hoehen = w.hoehen(seite)
        if hoehen is None:
            erg.begruendung = _ohne_zugbewehrung(M_Ed)
            return erg
        erg.d, erg.d_v = hoehen

        # Zug braucht keinen Sonderfall: er macht m_Dd negativ (siehe
        # widerstand). Frueher setzte hier einer v_Rd kurzerhand auf null.
        punkt = w.widerstand(seite, M_Ed=M_Ed, N_Ed=N_Ed, m_Rd=m_Rd)
        erg.m_Dd = punkt.m_Dd
        erg.eps_v = punkt.eps_v
        erg.k_d = punkt.k_d
        erg.v_Rd = punkt.v_Rd
        erg.plastisch = punkt.plastisch

        if punkt.grund:
            erg.begruendung = punkt.grund
            return erg

        erg.ausgang = Vergleich(self._einwirkung(fall), self._widerstand(erg))
        erg.begruendung = (
            f"V_Rd = k_d · τ_cd · d_v = {erg.k_d:.4f} · "
            f"{Groesse.aus_si(w.tau_cd, N_PRO_MM2).formatiert(4)} N/mm² · "
            f"{Groesse.aus_si(erg.d_v, MM).formatiert(1)} mm "
            f"= {erg.v_Rd / 1e3:.1f} kN/m.")
        return erg

    # -- Mitschrift -----------------------------------------------------------

    def _protokoll_ansatz(self, p: Protokoll, e: Eingaben) -> None:
        p.titel(T("Querkraft – {self.richtung.beschriftung}", self=self))
        p.erklaerung(
            T("Querkraftwiderstand ohne Querkraftbewehrung. Massgebend sind die statische Höhe "
              "der gezogenen Bewehrung, die Grösstkorngrösse und die nominelle Dehnung der "
              "Zugbewehrung.")
        )
        # Bei einem Stahl mit seinem Zeichen; bei zweien das allgemeine --
        # welcher gilt, steht bei jedem Fall.
        s = {"tau_cd": e["tau_cd"].symbol}
        for kennwert, allgemein in (("f_yd", "f_{yd}"), ("E_s", "E_s")):
            zeichen = {e[st.eingabename(kennwert)].symbol for st in staehle(self.posten)}
            s[kennwert] = zeichen.pop() if len(zeichen) == 1 else allgemein
        p.ansatz(
            rf"V_{{Rd}} = k_d \cdot {s['tau_cd']} \cdot d_v \qquad "
            r"k_d = \frac{1}{1 + \varepsilon_v \cdot d \cdot k_g}",
            titel=T("Ansatz"), referenz="SIA 262:2025, 4.3.3.2.1, (35), (36)", name=OHNE_BUEGEL)
        p.ansatz(
            r"m_{Dd} = -\frac{N_{Ed} \cdot h}{6} \qquad "
            rf"\varepsilon_v = \frac{{{s['f_yd']} \cdot \left(\left|m_{{Ed}}\right| "
            r"- m_{Dd}\right)}"
            rf"{{{s['E_s']} \cdot \left(\left|m_{{Rd}}(N_{{Ed}})\right| - m_{{Dd}}\right)}}",
            titel=T("Dekompressionsmoment und Dehnung"), referenz=REFERENZ_DEHNUNG)
        p.erklaerung(
            T("N_Ed zählt mit Vorzeichen, Zug positiv: Druck hebt das Dekompressionsmoment und "
              "entlastet, Zug macht es negativ und vergrössert die Dehnung. Da der Widerstand "
              "über m_Ed und N_Ed von der Einwirkung abhängt, wird er für jede Kombination "
              "einzeln bestimmt.")
        )
        # Grösstkorn und Einlage gehen nur hier ein. Sie stehen darum
        # hier und nicht am Anfang der Plattenanalyse, wo sie zwischen
        # Abmessungen und Bewehrung niemandem etwas sagen.
        for name in ("D_max", "einlagenhoehe"):
            p.wert(e[name])

    def _protokoll_fall(
        self, p: Protokoll, e: Eingaben, erg: ErgebnisOhneBuegel, k_g: Wert,
        mn: MNBefund,
    ) -> None:
        """
        Die vollstaendige Rechnung eines Falls, mit Zahlen in jeder Zeile.

        Frueher stand hier nur der Ansatz und eine Ergebnistabelle -- damit war
        der Querkraftwiderstand die einzige Zahl im ganzen Werkzeug, die man
        nicht nachrechnen konnte.
        """
        fall = erg.fall
        M_Ed, N_Ed = fall.M_Ed.si, fall.N_Ed.si

        p.titel(T("Querkraftnachweis – {fall.name}", fall=fall), ebene=3)
        self._protokoll_einwirkung(p, fall)

        # Ohne Bewehrung auf der gezogenen Seite gibt es kein d -- und nichts
        # weiter herzuleiten.
        if not erg.zugposten:
            p.text(erg.begruendung)
            return

        werte = Zwischenwerte(f"{self.id}.{fall.kennung}")
        d, d_v = protokoll_hoehen(p, werte, e, erg.zugposten, erg.d, erg.d_v,
                                  seite=Zugseite.aus_moment(M_Ed))

        m_Dd = werte.moment("m_Dd", "m_{Dd}", erg.m_Dd)
        p.formel(m_Dd, r"-\frac{@N_Ed \cdot @h}{6}",
                 {"N_Ed": werte.kraft("N_Ed", "N_{Ed}", N_Ed), "h": e["h"]},
                 titel=T("Dekompressionsmoment"), referenz=REFERENZ_DEKOMPRESSION)

        if not erg.machbar:
            p.text(erg.begruendung)
            return

        # Der Momentenwiderstand, mit dem gleich gerechnet wird, hängt von der
        # wirkenden Normalkraft ab. Wo er auf dem Polygon herkommt, steht hier
        # -- geschrieben vom M-N-Nachweis, der es gerechnet hat.
        bei_n = mn.widerstand_bei_n(fall.name)
        if bei_n is not None:
            protokoll_widerstand(
                p, bei_n, basis=werte.basis,
                titel=T("Momentenwiderstand bei N_Ed = {n_ed:.1f} kN", n_ed=N_Ed / 1000.0))

        m_Ed = werte.moment("m_Ed", "m_{Ed}", M_Ed)
        m_Rd = werte.moment("m_Rd", "m_{Rd}(N_{Ed})", erg.m_Rd)
        eps_v = werte.dehnung("eps_v", r"\varepsilon_v", erg.eps_v, stellen=3)
        f_yd, E_s = self.zugstahl(e, Zugseite.aus_moment(M_Ed))
        stahl = {"f_yd": f_yd, "E_s": E_s}
        if erg.eps_v == 0.0:
            p.text(T("|m_Ed| = {m_Ed} kNm ≤ m_Dd = {m_Dd} kNm → ungerissen, ε_v = 0.",
                     m_Ed=Groesse.aus_si(abs(M_Ed), KNM).formatiert(1), m_Dd=m_Dd.formatiert()))
        elif erg.plastisch:
            # Die Dehnung folgt hier nicht der Formel darüber -- sie ist fest.
            # Stünde die Formel mit den Zahlen da, ergäbe sie etwas anderes
            # als das Resultat daneben.
            p.text(T("|m_Ed| = {groesse_aus_si_abs_m_ed} kNm > m_Rd(N_Ed) = {m_rd_formatiert} "
                     "kNm → Bewehrung fliesst, ε_v fest.",
                     groesse_aus_si_abs_m_ed=Groesse.aus_si(abs(M_Ed), KNM).formatiert(1),
                     m_rd_formatiert=m_Rd.formatiert()))
            p.formel(eps_v, rf"{PLASTISCH} \cdot \frac{{@f_yd}}{{@E_s}}", stahl,
                     titel=DEHNUNG, referenz=REFERENZ_PLASTISCH, kurz=Kurz.EINSETZEN)
        else:
            p.formel(
                eps_v,
                r"\frac{@f_yd \cdot \left(\left|@m_Ed\right| - @m_Dd\right)}"
                r"{@E_s \cdot \left(\left|@m_Rd\right| - @m_Dd\right)}",
                {**stahl, "m_Ed": m_Ed, "m_Dd": m_Dd, "m_Rd": m_Rd},
                titel=DEHNUNG, referenz=REFERENZ_DEHNUNG, kurz=Kurz.EINSETZEN)

        protokoll_ohne_buegel(p, werte, self._widerstand(erg), k_d=erg.k_d, eps_v=eps_v,
                              d=d, d_v=d_v, k_g=k_g, tau_cd=tau_cd_wert(werte, e))

        self._protokoll_grad(p, erg)
