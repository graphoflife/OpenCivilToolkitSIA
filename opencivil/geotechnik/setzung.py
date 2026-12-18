"""
opencivil/geotechnik/setzung.py -- die Setzung eines Flachfundaments auf geschichtetem Baugrund.

VERANTWORTUNG:
Das :class:`Setzungsfundament` -- die Lastfläche L × B, die Pressungen in der
Sohle, die zulässige Setzung und die Schichten des Baugrunds, als Vorgaben
im Rechenwerk, je Schicht mit den M_E-Werten ihres Bodens, eines Materials
(:class:`~opencivil.geotechnik.boden.Bodenwert`) -- und der Nachweis
:class:`Setzung`: s ≤ s_zul.

DAS VERFAHREN (Kap. 8.2 bis 8.5):
Jede Schicht wird in gleich dicke Teilschichten von höchstens Δz_max
zerlegt; eine Schichtgrenze ist immer auch eine Grenze von Teilschichten. Je
Teilschicht::

    Δs = J̄ · q_W · Δz / M'_E + J̄ · q_E · Δz / M_E        J̄ = (J_o + J_u) / 2

Die Pressung aus Wiederbelastung q_W rechnet mit dem Modul der
Wiederbelastung M'_E, die aus Erstbelastung q_E mit dem der Erstbelastung M_E
(Kap. 8.5); beide gibt der Benutzer getrennt an. J̄ mittelt den
Einflussfaktor an Ober- und Unterkante, wie die Spalte «J_K mittel» der
Tabelle 8.4. Die Setzung ist die Summe über alle Teilschichten; unter der
untersten Schicht gilt der Baugrund als unzusammendrückbar (Bild 8.1).

DER EINFLUSSFAKTOR (Kap. 3.7, Bild 3.15; Anhang, Tabelle A1):
Die Zusatzspannung unter einer gleichmässig belasteten Rechteckfläche nach
Boussinesq, Δσ'_z = J · q. Unter einer Ecke eines Rechtecks a × b in der
Tiefe z (:func:`einflussfaktor_ecke`)::

    J_E = 1/(2π) · [arctan(a b / (z R)) + a b z / R · (1/(a² + z²) + 1/(b² + z²))]
    R   = √(a² + b² + z²)

Unter einem anderen Punkt der Fläche die Summe der vier Rechtecke, die sich in
ihm treffen (:func:`einflussfaktor`), wie Bild 3.15 sie überlagert. Welcher Punkt, sagt die
:class:`Steifigkeit` (Kap. 8.10): beim starren Fundament der kennzeichnende
Punkt K, 0.13 L und 0.13 B von einer Ecke (Bild 8.15) -- dort setzt sich die
schlaffe Last so stark, wie sich das starre Fundament im Mittel setzt; beim
schlaffen die Mitte, wo die Setzungsmulde am tiefsten ist.

DER STREIFEN (:class:`~opencivil.geotechnik.fundamentform.Fundamentform`):
L geht gegen unendlich. Die Rechtecke um den Punkt reichen dann längs nach
beiden Seiten ins Unendliche, und J_E hat einen Grenzwert, a → ∞::

    J_E,∞ = 1/(2π) · [arctan(b / z) + b z / (b² + z²)]
    J     = 2 · [J_E,∞(y) + J_E,∞(B - y)]

R wächst wie a: a b / (z R) geht gegen b / z, der Summand mit
1 / (a² + z²) gegen null und a / R gegen eins. Unter der Mitte ist das die
Formel der unendlich langen Streifenlast in Kap. 3.5, σ_z = q/π · (ε +
sin ε). Der Punkt K liegt 0.13 B vom Rand, als Grenzfall des Rechtecks: so
rechnet auch die Spalte L/B = ∞ der Tabelle 8.5 (tests/test_setzung.py).

QUELLE:
Lang, Huder, Amann, Puzrin: Bodenmechanik und Grundbau, 8. Aufl. 2007, Kap. 8
«Setzungsberechnung»; der Abschnitt steht an jeder Formel, «Kap.» meint
dieses Buch. Die Formel für J_E steht dort im Anhang, zu Tabelle A1, und die
Überlagerung in Kap. 3.7. Sie gibt die Tabellen A1 und A2 wieder, J_K der
Tabelle 8.4 auf die gedruckte Stelle und die Grenztiefen der Tabelle 8.5 so
genau, wie sie dort stehen (tests/test_setzung.py).

EINHEITEN:
Alles in SI-Basis.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Dict, List, Sequence, Tuple

from opencivil.core.berechnung import Ausfuehrung, Berechnung, Eingabebezug, Eingaben
from opencivil.core.nachweis import OHNE_EINWIRKUNG, UNBESCHRAENKT, Nachweis, Vergleich, grad_def
from opencivil.core.einheiten import KN_PRO_M2, M, MM, MN_PRO_M2, Groesse, fest
from opencivil.core.latex import Mathe, Zelle, als_text, angabe, formeltext
from opencivil.core.protokoll import (
    Abschnitt, GleichungBlock, Protokoll, TabellenBlock, Zwischenwerte,
)
from opencivil.core.rechenobjekt import Rechenobjekt
from opencivil.core.sprache import T, normstelle
from opencivil.core.vorgaben import SCHICHT, Feld, Gruppe
from opencivil.core.wahl import Wahl
from opencivil.core.wert import Wert, WertDef
from opencivil.geotechnik.boden import Bodenwert
from opencivil.geotechnik.fundamentform import Fundamentform
from opencivil.material.basis import Baustoff

#: Wo der kennzeichnende Punkt K liegt: 0.13 L und 0.13 B von einer Ecke (Bild 8.15).
K = 0.13

#: Die Abschnitte des Buches, an den Formeln als Referenz.
KAP_PRINZIP = "Kap. 8.2"
KAP_EINFLUSSFAKTOR = "Kap. 3.7, Bild 3.15; Anhang, Tabelle A1"
KAP_STREIFEN = "Kap. 3.5; Anhang, Tabelle A1"
KAP_TABELLE = "Kap. 8.3, Tabelle 8.4"
KAP_EINFLUSSTIEFE = "Kap. 8.4"
KAP_WIEDERBELASTUNG = "Kap. 8.5"
KAP_STEIFIGKEIT = "Kap. 8.10, Bild 8.15"

#: Die Einheit der M_E-Werte in den Köpfen der Tabellen.
MODUL = MN_PRO_M2.latex


class Steifigkeit(Wahl):
    """
    Ob das Fundament der Setzungsmulde folgt -- und darum, unter welchem Punkt
    gerechnet wird (Kap. 8.10).
    """

    STARR = "starr"
    SCHLAFF = "schlaff"

    @property
    def beschriftung(self) -> str:
        """Wie sie an der Maske heisst."""
        return {Steifigkeit.STARR: T("starr – Punkt K"),
                Steifigkeit.SCHLAFF: T("schlaff – Mitte")}[self]

    @property
    def punkt(self) -> str:
        """Wie der Punkt heisst, unter dem gerechnet wird."""
        return {Steifigkeit.STARR: T("Punkt K"), Steifigkeit.SCHLAFF: T("Mitte")}[self]

    @property
    def fall(self) -> str:
        """Wie die Zeile der Zusammenfassung heisst: «starr, Punkt K»."""
        return {Steifigkeit.STARR: T("starr, Punkt K"),
                Steifigkeit.SCHLAFF: T("schlaff, Mitte")}[self]

    @property
    def zeichen(self) -> str:
        """Sein Zeichen, in jeder Sprache dasselbe: K, oder M für die Mitte."""
        return {Steifigkeit.STARR: "K", Steifigkeit.SCHLAFF: "M"}[self]

    def lage(self, L: float, B: float) -> Tuple[float, float]:
        """
        Wo dieser Punkt liegt, von einer Ecke aus: längs L und längs B, in m
        -- am Streifen, L unendlich, längs L im Unendlichen.
        """
        if self is Steifigkeit.STARR:
            return K * L, K * B
        return L / 2.0, B / 2.0


# ===========================================================================
# Der Einflussfaktor
# ===========================================================================


def einflussfaktor_ecke(a: float, b: float, z: float) -> float:
    """
    J_E unter einer Ecke der gleichmässig belasteten Rechteckfläche a × b, in
    der Tiefe z -- in m. In der Sohle ein Viertel: die vier Rechtecke um einen
    Punkt tragen dort zusammen die ganze Pressung. Ist ``a`` unendlich, sein
    Grenzwert (Dateikopf, «Der Streifen»).
    """
    if a <= 0.0 or b <= 0.0:
        return 0.0
    if z <= 0.0:
        return 0.25
    if math.isinf(a):
        return (math.atan(b / z) + b * z / (b * b + z * z)) / (2.0 * math.pi)
    R = math.sqrt(a * a + b * b + z * z)
    return (math.atan(a * b / (z * R))
            + a * b * z / R * (1.0 / (a * a + z * z) + 1.0 / (b * b + z * z))) / (2.0 * math.pi)


def einflussfaktor(L: float, B: float, x: float, y: float, z: float) -> float:
    """
    J unter dem Punkt (x, y) der Fläche L × B, in der Tiefe z: die vier
    Rechtecke, die sich in ihm treffen. x längs L, y längs B, von einer Ecke
    aus; alles in m. Ist ``L`` unendlich, ein Streifen: längs reichen die
    Rechtecke nach beiden Seiten ins Unendliche, und x zählt nicht.
    """
    laengs = (math.inf, math.inf) if math.isinf(L) else (x, L - x)
    return sum(einflussfaktor_ecke(a, b, z) for a in laengs for b in (y, B - y))


def einflusslinie(L: float, B: float, x: float, y: float, tiefe: float,
                  schritte: int = 60) -> List[Tuple[float, float]]:
    """
    J über die Tiefe, von der Sohle bis ``tiefe`` -- für das Bild. Die
    Schritte werden zur Sohle hin dichter: dort ändert sich J am schnellsten.
    """
    tiefen = [tiefe * (i / schritte) ** 2 for i in range(schritte + 1)]
    return [(z, einflussfaktor(L, B, x, y, z)) for z in tiefen]


# ===========================================================================
# Das Fundament
# ===========================================================================

def _fundament(form: Fundamentform) -> Tuple[Feld, ...]:
    """Die Seiten der Lastfläche -- am Streifen nur B: seine Länge ist unendlich."""
    breite = Feld("B", "B", M, T("Breite des Fundaments"), 2, beschriftung=T("Breite"),
                  schritt=0.1)
    if form.streifen:
        return (breite,)
    return (breite,
            Feld("L", "L", M, T("Länge des Fundaments"), 2, beschriftung=T("Länge"), schritt=0.1))


#: Die Vorgaben der Setzung, je Kasten der Herleitung und Karte der Maske
#: (:mod:`opencivil.core.vorgaben`).
VORGABEN = (
    Gruppe(T("Fundament"), _fundament, nach=("form",)),
    Gruppe(T("Pressung in der Sohle"), lambda: (
        Feld("q_W", "q_W", KN_PRO_M2, T("Pressung aus Wiederbelastung"), 1, KAP_WIEDERBELASTUNG,
             beschriftung=T("Wiederbelastung"), schritt=5,
             hinweis=T("bis zu der Spannung, die der Boden schon getragen hat")),
        Feld("q_E", "q_E", KN_PRO_M2, T("Pressung aus Erstbelastung"), 1, KAP_WIEDERBELASTUNG,
             beschriftung=T("Erstbelastung"), schritt=5,
             hinweis=T("was darüber hinausgeht und den Boden zum ersten Mal belastet")),
    )),
    Gruppe(T("Nachweis"), lambda: (
        Feld("s_zul", "s_{zul}", MM, T("Zulässige Setzung, je Bauwerk festzulegen"), 1,
             "SIA 267:2013, 8.5.4.1; Kap. 8.12", beschriftung=T("Zulässige Setzung")),
        Feld("dz", r"\Delta z_{max}", M, T("Grösste Dicke einer Teilschicht"), 2, "Kap. 8.3",
             beschriftung=T("Teilschichten höchstens"), schritt=0.1,
             hinweis=T("jede Schicht wird in gleich dicke Teilschichten geteilt")),
    )),
)

#: Im Gebrauch ohne Partialfaktor (SIA 267:2013, 5.3.2.8): M_E, wie gemessen.
_MODUL = "Kap. 5.3, 8.5; SIA 267:2013, 5.3.2.8"

#: Die Vorgaben jeder Schicht, je mit ihrer Nummer -- in der Herleitung ein
#: Kasten je Schicht, in der Maske eine Zeile.
JE_SCHICHT = (Gruppe(SCHICHT, lambda: (
    Feld("d", "d", M, T("Dicke der #"), 2, schritt=0.5),
)),)

#: Was jede Schicht aus ihrem Boden liest: seine M_E-Werte, im Kasten der
#: Schicht nach der Dicke (:class:`~opencivil.geotechnik.boden.Bodenwert`).
#: Bis 2026-12-18 Vorgaben der Schicht.
AUS_DEM_BODEN = (
    Feld("M_E", "M_E", MN_PRO_M2, T("M_E-Wert der #, Erstbelastung"), 1, _MODUL),
    Feld("M_E_strich", "M'_E", MN_PRO_M2, T("M_E-Wert der #, Wiederbelastung"), 1, _MODUL),
)


@dataclass(frozen=True)
class Schicht:
    """Eine Schicht des Baugrunds, von der Sohle an nach unten gezählt."""

    name: str
    d: Groesse
    """Die Dicke der Schicht."""

    boden: Baustoff
    """Der Boden, ein Material: seine M_E-Werte bei Erst- und Wiederbelastung."""


@dataclass
class Setzungsfundament(Rechenobjekt):
    """
    Ein Flachfundament auf geschichtetem Baugrund: die Eingaben als Vorgaben
    im Rechenwerk. ``B`` und ``L`` sind die Seiten der Lastfläche -- ein
    Streifen (``form``) liest L nicht; die Schichten liegen von der Sohle an
    nach unten, z wird ab der Sohle gemessen.
    """

    WAS = T("Setzung")

    name: str
    form: Fundamentform
    B: Groesse
    L: Groesse
    q_W: Groesse
    q_E: Groesse
    s_zul: Groesse
    dz: Groesse
    steifigkeit: Steifigkeit
    schichten: Sequence[Schicht]
    praefix: str

    definitionen: Dict[str, WertDef] = field(default_factory=dict, init=False)
    berechnungen: List[Berechnung] = field(default_factory=list, init=False)

    def __post_init__(self) -> None:
        self.id = self.praefix
        self._aufbauen()

    @property
    def abschnitt(self) -> Abschnitt:
        """Ueberschrift, unter der das Fundament in der Herleitung steht."""
        return Abschnitt(T("Setzung: {name}", name=self.name), self.id, thema=T("Setzung"))

    def _aufbauen(self) -> None:
        # Je Gruppe ein Kasten in der Herleitung, je Schicht einer -- wie beim Grundbruch.
        for gruppe in VORGABEN:
            for f in gruppe.fuer(self):
                self._vorgabe(f, gruppe.titel, getattr(self, f.kurz))
        for i, schicht in enumerate(self.schichten, start=1):
            kasten = T("Schicht {nummer}: {name}", nummer=i, name=schicht.name)
            for gruppe in JE_SCHICHT:
                for f in gruppe.fuer(schicht):
                    self._vorgabe(f.nummeriert(i), kasten, getattr(schicht, f.kurz))
            for f in AUS_DEM_BODEN:
                feld = f.nummeriert(i)
                wert = Bodenwert(feld, self.id, self.abschnitt, kasten, schicht.boden, f.kurz)
                self.definitionen[feld.kurz] = wert.ausgabe
                self.berechnungen.append(wert)

    def _vorgabe(self, f: Feld, gruppe: str, groesse: Groesse) -> None:
        d, vorgabe = f.vorgabe(self.id, self.abschnitt, gruppe, groesse)
        self.definitionen[f.kurz] = d
        self.berechnungen.append(vorgabe)


# ===========================================================================
# Befund
# ===========================================================================


@dataclass(frozen=True)
class Teilschicht:
    """Eine Zeile der Tabelle: Tiefen in m ab der Sohle, Setzungen in m."""

    schicht: int
    """Die Schicht, in der sie liegt -- ihr Platz in der Liste, ab null."""

    z_o: float
    z_u: float
    J_o: float
    J_u: float
    ds_W: float
    ds_E: float

    @staticmethod
    def mittel(J_o: float, J_u: float) -> float:
        """Der Einflussfaktor einer Teilschicht: an Ober- und Unterkante gemittelt (Tabelle 8.4)."""
        return (J_o + J_u) / 2.0

    @property
    def J(self) -> float:
        return self.mittel(self.J_o, self.J_u)


@dataclass(frozen=True)
class Schichtsetzung:
    """Was eine Schicht zur Setzung beiträgt -- Tiefen in m ab der Sohle, Setzungen in m."""

    name: str
    z_o: float
    z_u: float
    s_W: float
    s_E: float

    @property
    def s(self) -> float:
        return self.s_W + self.s_E


@dataclass
class Setzungsbefund:
    """Was ausser dem Erfüllungsgrad bleibt -- für die Zusammenfassung und das Bild."""

    punkt: Tuple[float, float]
    """Wo gerechnet wurde, von einer Ecke aus: längs L und längs B, in m."""

    teilschichten: List[Teilschicht]
    schichten: List[Schichtsetzung]
    J_fuss: float
    """Der Einflussfaktor am Fuss der untersten Schicht."""

    @property
    def s_W(self) -> float:
        return sum(s.s_W for s in self.schichten)

    @property
    def s_E(self) -> float:
        return sum(s.s_E for s in self.schichten)

    @property
    def s(self) -> float:
        return self.s_W + self.s_E


# ===========================================================================
# Der Nachweis
# ===========================================================================


class Setzung(Nachweis):
    """
    Die Setzung unter dem Punkt, den die Steifigkeit des Fundaments
    bestimmt, gegen die zulässige: s ≤ s_zul, der Erfüllungsgrad s_zul / s.
    """

    THEMA = T("Setzung")
    ART = "s"

    def __init__(self, fundament: Setzungsfundament) -> None:
        if not fundament.schichten:
            raise ValueError(T("Die Setzung braucht mindestens eine Schicht."))
        self.fundament = fundament
        basis = f"{fundament.id}.nachweis.setzung"
        self.d_grad: WertDef = grad_def(f"{basis}.erfuellungsgrad", r"\alpha_{eff,s}",
                                        T("Erfüllungsgrad Setzung"))
        namen = (["B"] + ([] if fundament.form.streifen else ["L"])
                 + ["q_W", "q_E", "s_zul", "dz"])
        for i in range(1, len(fundament.schichten) + 1):
            namen += [f"d_{i}", f"M_E_{i}", f"M_E_strich_{i}"]
        super().__init__(basis, ausgaben=[self.d_grad],
                         bezuege=[Eingabebezug(n, fundament.id_von(n)) for n in namen],
                         titel=T("Setzung – {fundament.name}", fundament=fundament),
                         abschnitt=fundament.abschnitt)

    def pruefe(self, e: Eingaben, p: Protokoll) -> Ausfuehrung:
        p.titel(T("Setzung"))
        p.erklaerung(
            T("Unter der Last drückt sich das Korngerüst des Bodens zusammen. Je Teilschicht "
              "zählt die Zusatzspannung, die von der Pressung in der Sohle in ihrer Tiefe noch "
              "ankommt, und der M_E-Wert ihrer Schicht: was den Boden nur wieder so stark "
              "belastet, wie er schon einmal belastet war, mit dem Modul der Wiederbelastung "
              "M'_E, was darüber hinausgeht, mit dem der Erstbelastung M_E. Unter der untersten "
              "Schicht gilt der Baugrund als unzusammendrückbar.")
        )
        p.ansatz(
            r"\Delta s = \frac{\bar{J} \, q_W \, \Delta z}{M'_E}"
            r" + \frac{\bar{J} \, q_E \, \Delta z}{M_E} \qquad"
            r" \bar{J} = \frac{J_o + J_u}{2} \qquad s = \sum \Delta s",
            titel=T("Setzung einer Teilschicht"), referenz=KAP_WIEDERBELASTUNG,
            name="Setzung einer Teilschicht")

        x, y = self._punkt(e, p)
        teilschichten = self._teilschichten(e, p, x, y)
        befund = self._schichten(e, p, teilschichten, x, y)
        return self._nachweis(e, p, befund)

    # -- Der Punkt und sein Einflussfaktor ----------------------------------

    def _laenge(self, e: Eingaben) -> float:
        """L in m -- am Streifen unendlich (Dateikopf, «Der Streifen»)."""
        return math.inf if self.fundament.form.streifen else e["L"].groesse.si

    def _punkt(self, e: Eingaben, p: Protokoll) -> Tuple[float, float]:
        """Wo gerechnet wird -- K oder die Mitte --, mit der Formel für J darunter."""
        steifigkeit = self.fundament.steifigkeit
        starr = steifigkeit is Steifigkeit.STARR
        p.titel(T("Einflussfaktor unter dem Punkt K") if starr
                else T("Einflussfaktor unter der Mitte"), ebene=3)
        if self.fundament.form.streifen:
            return self._punkt_am_streifen(e, p, steifigkeit)
        B, L = e["B"], e["L"]
        x_si, y_si = steifigkeit.lage(L.groesse.si, B.groesse.si)
        if starr:
            p.text(T("Starres Fundament: gerechnet wird im kennzeichnenden Punkt K – dort setzt "
                     "sich die schlaffe Last so stark, wie sich das starre Fundament im Mittel "
                     "setzt."))
            wer, referenz = T("des Punktes K"), KAP_STEIFIGKEIT
            vorlagen = (r"0.13 \cdot @L", r"0.13 \cdot @B")
        else:
            p.text(T("Schlaffes Fundament: gerechnet wird unter der Mitte, wo die Setzungsmulde "
                     "am tiefsten ist."))
            wer, referenz = T("der Mitte"), "Kap. 8.10"
            vorlagen = (r"\frac{@L}{2}", r"\frac{@B}{2}")
        werte = Zwischenwerte(self.id)
        for achse, si, seite, vorlage in (("x", x_si, L, vorlagen[0]),
                                          ("y", y_si, B, vorlagen[1])):
            laengs = "L" if achse == "x" else "B"
            wert = werte.wert(achse, f"{achse}_{steifigkeit.zeichen}", Groesse.aus_si(si, M), 2,
                              T("Lage des Punktes längs {laengs}", laengs=laengs))
            p.formel(wert, vorlage, {laengs: seite},
                     titel=T("Abstand {wer} von der Ecke, längs {laengs}", wer=wer, laengs=laengs),
                     referenz=referenz,
                     name=f"Lage des Punktes längs {laengs}")
        p.ansatz(
            r"\begin{aligned} J &= J_E(x, y) + J_E(L - x, y) + J_E(x, B - y) + J_E(L - x, B - y)"
            r" \\ J_E(a, b) &= \frac{1}{2\pi} \left[\arctan\frac{a \, b}{z \, R}"
            r" + \frac{a \, b \, z}{R} \left(\frac{1}{a^2 + z^2} + \frac{1}{b^2 + z^2}\right)"
            r"\right] \qquad R = \sqrt{a^2 + b^2 + z^2} \end{aligned}",
            titel=T("Einflussfaktor nach Boussinesq in der Tiefe z: die vier Rechtecke, die sich "
                    "im Punkt treffen"), referenz=KAP_EINFLUSSFAKTOR,
            name="Einflussfaktor der Rechtecklast")
        return x_si, y_si

    def _punkt_am_streifen(self, e: Eingaben, p: Protokoll,
                           steifigkeit: Steifigkeit) -> Tuple[float, float]:
        """
        Am Streifen nur die Lage quer, y -- längs liegt der Punkt überall
        gleich --, und J als Grenzwert der Eckformel (Dateikopf).
        """
        B = e["B"]
        x_si, y_si = steifigkeit.lage(math.inf, B.groesse.si)
        if steifigkeit is Steifigkeit.STARR:
            p.text(T("Starrer Streifen: gerechnet wird im kennzeichnenden Punkt K, 0.13 B vom "
                     "Rand, wie am Rechteck, dessen Länge gegen unendlich geht."))
            wer, referenz, vorlage = T("des Punktes K"), KAP_STEIFIGKEIT, r"0.13 \cdot @B"
        else:
            p.text(T("Schlaffer Streifen: gerechnet wird unter der Mitte, wo die Setzungsmulde "
                     "am tiefsten ist."))
            wer, referenz, vorlage = T("der Mitte"), "Kap. 8.10", r"\frac{@B}{2}"
        werte = Zwischenwerte(self.id)
        y = werte.wert("y", f"y_{steifigkeit.zeichen}", Groesse.aus_si(y_si, M), 2,
                       T("Lage des Punktes längs {laengs}", laengs="B"))
        p.formel(y, vorlage, {"B": B}, titel=T("Abstand {wer} vom Rand", wer=wer),
                 referenz=referenz, name="Lage des Punktes quer zum Streifen")
        p.ansatz(
            r"\begin{aligned} \lim_{a \to \infty} \frac{a \, b}{z \, R} &= \frac{b}{z} \qquad"
            r" \lim_{a \to \infty} \frac{a \, b \, z}{R \left(a^2 + z^2\right)} = 0 \qquad"
            r" \lim_{a \to \infty} \frac{a \, b \, z}{R \left(b^2 + z^2\right)}"
            r" = \frac{b \, z}{b^2 + z^2} \\"
            r" J_{E,\infty}(b) &= \lim_{a \to \infty} J_E(a, b) = \frac{1}{2\pi} \left["
            r"\arctan\frac{b}{z} + \frac{b \, z}{b^2 + z^2}\right] \\"
            r" J &= 2 \left[J_{E,\infty}(y) + J_{E,\infty}(B - y)\right] \end{aligned}",
            titel=T("Einflussfaktor des Streifens: die Eckformel, wenn die Länge a gegen unendlich "
                    "geht – je Seite des Punktes zwei Rechtecke, nach beiden Richtungen längs"),
            referenz=KAP_STREIFEN, name="Einflussfaktor der Streifenlast")
        return x_si, y_si

    # -- Die Teilschichten --------------------------------------------------

    def _teilschichten(self, e: Eingaben, p: Protokoll, x: float, y: float) -> List[Teilschicht]:
        """Jede Schicht in gleich dicke Teilschichten, je eine Zeile der Tabelle."""
        f = self.fundament
        L, B = self._laenge(e), e["B"].groesse.si
        q_W, q_E = e["q_W"].groesse.si, e["q_E"].groesse.si
        dz_max = e["dz"].groesse.si
        p.titel(T("Teilschichten"), ebene=3)
        p.text(T("Jede Schicht in gleich dicke Teilschichten von höchstens Δz_max = "
                 "{dz} m; J an Ober- und Unterkante, gemittelt ({kap}). z ab der Sohle.",
                 dz=e['dz'].formatiert(), kap=normstelle(KAP_TABELLE)))
        teile: List[Teilschicht] = []
        oben, J_o = 0.0, einflussfaktor(L, B, x, y, 0.0)
        for i in range(1, len(f.schichten) + 1):
            d = e[f"d_{i}"].groesse.si
            M_E, M_W = e[f"M_E_{i}"].groesse.si, e[f"M_E_strich_{i}"].groesse.si
            n = max(1, math.ceil(d / dz_max - 1e-9))
            for k in range(n):
                z_o, z_u = oben + d * k / n, oben + d * (k + 1) / n
                J_u = einflussfaktor(L, B, x, y, z_u)
                J = Teilschicht.mittel(J_o, J_u)
                teile.append(Teilschicht(schicht=i - 1, z_o=z_o, z_u=z_u, J_o=J_o, J_u=J_u,
                                         ds_W=J * q_W * (z_u - z_o) / M_W,
                                         ds_E=J * q_E * (z_u - z_o) / M_E))
                J_o = J_u
            oben += d
        # Die M_E-Werte stehen je Schicht in der Tabelle danach -- hier hätten
        # sie die Tabelle breiter gemacht als die Tafel.
        p.tabelle(
            kopf=[T("Schicht"), Mathe(r"z_o\ [\mathrm{m}]"), Mathe(r"z_u\ [\mathrm{m}]"),
                  Mathe("J_o"), Mathe("J_u"), Mathe(r"\bar{J}"),
                  Mathe(r"\Delta s_W\ [\mathrm{mm}]"), Mathe(r"\Delta s_E\ [\mathrm{mm}]")],
            zeilen=[[f.schichten[t.schicht].name, Mathe(fest(t.z_o, 2)), Mathe(fest(t.z_u, 2)),
                     Mathe(fest(t.J_o, 3)), Mathe(fest(t.J_u, 3)), Mathe(fest(t.J, 3)),
                     Mathe(fest(t.ds_W / MM.faktor, 2)), Mathe(fest(t.ds_E / MM.faktor, 2))]
                    for t in teile],
            titel=T("Setzung je Teilschicht"), ausrichtung="lrrrrrrr")
        return teile

    def _schichten(self, e: Eingaben, p: Protokoll, teile: Sequence[Teilschicht],
                   x: float, y: float) -> Setzungsbefund:
        """Die Teilschichten je Schicht zusammengezählt -- und was am Fuss noch ankommt."""
        f = self.fundament
        schichten: List[Schichtsetzung] = []
        for i, schicht in enumerate(f.schichten):
            eigene = [t for t in teile if t.schicht == i]
            schichten.append(Schichtsetzung(
                name=schicht.name, z_o=eigene[0].z_o, z_u=eigene[-1].z_u,
                s_W=sum(t.ds_W for t in eigene), s_E=sum(t.ds_E for t in eigene)))
        befund = Setzungsbefund(punkt=(x, y), teilschichten=list(teile), schichten=schichten,
                                J_fuss=teile[-1].J_u)
        p.tabelle(
            kopf=[T("Schicht"), Mathe(r"z_o\ [\mathrm{m}]"), Mathe(r"z_u\ [\mathrm{m}]"),
                  Mathe(rf"M'_E\ [{MODUL}]"), Mathe(rf"M_E\ [{MODUL}]"),
                  Mathe(r"s_W\ [\mathrm{mm}]"), Mathe(r"s_E\ [\mathrm{mm}]"),
                  Mathe(r"s\ [\mathrm{mm}]")],
            zeilen=[[s.name, Mathe(fest(s.z_o, 2)), Mathe(fest(s.z_u, 2)),
                     Mathe(fest(e[f"M_E_strich_{i}"].groesse.in_einheit(MN_PRO_M2), 1)),
                     Mathe(fest(e[f"M_E_{i}"].groesse.in_einheit(MN_PRO_M2), 1)),
                     Mathe(fest(s.s_W * 1e3, 2)), Mathe(fest(s.s_E * 1e3, 2)),
                     Mathe(fest(s.s * 1e3, 2))] for i, s in enumerate(schichten, start=1)],
            titel=T("Setzung je Schicht"), ausrichtung="lrrrrrrr")
        p.text(T("Am Fuss der untersten Schicht, z = {z} m unter der Sohle, kommt noch J = {J} der "
                 "Pressung an; darunter gilt der Baugrund als unzusammendrückbar ({kap}).",
                 z=fest(teile[-1].z_u, 2), J=fest(befund.J_fuss, 3),
                 kap=normstelle(KAP_EINFLUSSTIEFE)))
        return befund

    # -- Der Vergleich ------------------------------------------------------

    def _nachweis(self, e: Eingaben, p: Protokoll, befund: Setzungsbefund) -> Ausfuehrung:
        p.titel(T("Setzung gegen zulässige Setzung"), ebene=3)
        if e["q_W"].groesse.si == 0.0 and e["q_E"].groesse.si == 0.0:
            # Ohne Pressung setzt sich nichts -- bis 2026-11-19 stand eine frische
            # Setzung als «erfüllt, ∞» in der Zusammenfassung.
            p.text(OHNE_EINWIRKUNG)
            return Ausfuehrung({}, [self.urteil(self.d_grad, self._fall, UNBESCHRAENKT,
                                                OHNE_EINWIRKUNG)], befund)
        werte = Zwischenwerte(self.id)
        s_W = werte.laenge("s_W", "s_W", befund.s_W, T("Setzung aus Wiederbelastung"), stellen=1)
        p.formel(s_W, r"\sum \Delta s_W", {}, titel=T("Setzung aus Wiederbelastung"),
                 referenz=KAP_WIEDERBELASTUNG, name="Setzung aus Wiederbelastung")
        s_E = werte.laenge("s_E", "s_E", befund.s_E, T("Setzung aus Erstbelastung"), stellen=1)
        p.formel(s_E, r"\sum \Delta s_E", {}, titel=T("Setzung aus Erstbelastung"),
                 referenz=KAP_WIEDERBELASTUNG, name="Setzung aus Erstbelastung")
        s = werte.laenge("s", "s", befund.s, T("Setzung"), stellen=1)
        p.formel(s, "@s_W + @s_E", {"s_W": s_W, "s_E": s_E}, titel=T("Setzung"),
                 referenz=f"{KAP_PRINZIP}, 8.5", name="Gesamtsetzung")
        s_zul = e["s_zul"]
        v = Vergleich(s, s_zul)
        v.bedingung(p, T("Setzung gegen zulässige Setzung"))
        v.zeile(p, self.d_grad)
        urteil = self.urteil(self.d_grad, self._fall, v,
                             f"s = {s.formatiert()} mm {'≤' if v.erfuellt else '>'} "
                             f"s_zul = {s_zul.formatiert()} mm.")
        return Ausfuehrung({}, [urteil], befund)

    @property
    def _fall(self) -> str:
        """Wie die Zeile der Zusammenfassung heisst: unter welchem Punkt gerechnet wurde."""
        return self.fundament.steifigkeit.fall


# ===========================================================================
# Für die Zusammenfassung
# ===========================================================================


def angaben(fundament: Setzungsfundament, werte: Dict[str, Wert]) -> GleichungBlock:
    """
    Die Angaben über der Tabelle, aus den Werten der Lösung, wie sie gerechnet
    wurden: die Lastfläche -- am Streifen B und das Wort --, die Pressungen
    und wo gerechnet wird.
    """
    teile = [angabe(werte[fundament.id_von(n)]) for n in ("B", "L", "q_W", "q_E")
             if n in fundament.definitionen and fundament.id_von(n) in werte]
    if fundament.form.streifen:
        teile.insert(1, als_text(fundament.form.beschriftung))
    teile.append(als_text(fundament.steifigkeit.fall))
    return GleichungBlock(latex=formeltext(teile, r" \qquad "), titel=T("Angaben zum Fundament"))


def schichttabelle(fundament: Setzungsfundament, werte: Dict[str, Wert],
                   befund: Setzungsbefund) -> TabellenBlock:
    """Die Schichten, wie man sie im Schnitt sieht: Tiefe, M_E-Werte und ihr Beitrag zur Setzung."""
    def modul(kurz: str) -> Zelle:
        wert = werte.get(fundament.id_von(kurz))
        return Mathe(fest(wert.groesse.in_einheit(MN_PRO_M2), 1)) if wert is not None else "–"

    zeilen: List[List[Zelle]] = []
    for i, s in enumerate(befund.schichten, start=1):
        zeilen.append([s.name, Mathe(f"{fest(s.z_o, 2)} – {fest(s.z_u, 2)}"),
                       modul(f"M_E_{i}"), modul(f"M_E_strich_{i}"),
                       Mathe(fest(s.s_W * 1e3, 1)), Mathe(fest(s.s_E * 1e3, 1)),
                       Mathe(fest(s.s * 1e3, 1))])
    return TabellenBlock(
        kopf=[T("Schicht"), Mathe(r"z\ [\mathrm{m}]"), Mathe(rf"M_E\ [{MODUL}]"),
              Mathe(rf"M'_E\ [{MODUL}]"), Mathe(r"s_W\ [\mathrm{mm}]"),
              Mathe(r"s_E\ [\mathrm{mm}]"), Mathe(r"s\ [\mathrm{mm}]")],
        zeilen=zeilen, titel=T("Schichten"), ausrichtung="lrrrrrr")
