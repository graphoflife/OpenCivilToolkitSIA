"""
opencivil/geotechnik/fundament.py -- ein Flachfundament auf seinem Baugrund.

VERANTWORTUNG:
Das :class:`Fundament` -- die Zahlen seines Bodens, eines Materials
(:mod:`opencivil.geotechnik.boden`), Abmessungen, Gelände und Grundwasser
als Vorgaben, dazu die Bemessungswerte der Scherfestigkeit --, die
:class:`Kombination` einer Einwirkung und was die zwei Nachweise am
Fundament gemeinsam haben (:class:`Fundamentnachweis`): den Grundbruch
(:mod:`~opencivil.geotechnik.grundbruch`) und das Gleiten
(:mod:`~opencivil.geotechnik.gleiten`). Dazu die Angaben über der Tabelle
der Zusammenfassung (:func:`angaben`).

Gerechnet wird mit Bemessungswerten: phi_eff = arctan(tan phi'_k / gamma_phi)
und c_eff = c'_k / gamma_c, undrainiert s_u,d = s_u,k / gamma_cu (SIA
267:2013, 5.3.2.1, 5.3.2.2). Unter dem Grundwasser wiegt der Boden
gesaettigt, gamma' = gamma_g - gamma_w (Kap. 1.4 des Buches); bis
2026-12-18, als der Boden noch eine Raumlast hatte, gamma - gamma_w. Die
Zeichen sind die der Norm (1.2.1), wie bei Pfahl und Boeschung; bis
2026-12-11 standen phi_k und c_k ohne Strich.
Ein globaler Sicherheitsgrad wie F_stat des Buches kommt nicht dazu. Beide
Widerstände teilt der Widerstandsbeiwert gamma_R der Norm (8.5.2.1, (29)),
ein Feld mit der Vorgabe 1.2 (Benutzer, 2026-12-03); bis dahin galt fest
1.0.

WINKEL (Bild 9.2.15 in Lang, Huder, Amann, Puzrin: Bodenmechanik und
Grundbau, 8. Aufl. 2007):
alpha ist die Neigung der Sohle, positiv, wenn sie gegen T ansteigt -- das
Abgleiten wird schwerer; beta die Neigung des Geländes, positiv, wenn es vom
Fundament weg abfällt. N steht normal zur Sohle, T in ihrer Richtung.

EINHEITEN:
Alles in SI-Basis; die Winkel als Groessen in Grad.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Sequence, Tuple

from opencivil.core.berechnung import Berechnung, Eingabebezug, Formel
from opencivil.core.einheiten import EINHEITSLOS, GRAD, KN_PRO_M3, KPA, M, Groesse
from opencivil.core.latex import angabe
from opencivil.core.nachweis import Teilnachweis, Vergleich, grade_je_fall
from opencivil.core.protokoll import Abschnitt, GleichungBlock, Protokoll, Zwischenwerte
from opencivil.core.rechenobjekt import Rechenobjekt
from opencivil.core.sprache import T, normstelle, verbunden
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.core.wert import Wert, WertDef, kennung_aus
from opencivil.geotechnik.boden import Bodenwert
from opencivil.geotechnik.wasser import raumlast
from opencivil.geotechnik.verhalten import Verhalten
from opencivil.material.basis import Baustoff

#: Die dauernde Auflast neben dem Fundament, Kap. 9.2.5 des Buches.
KAP_AUFLAST = "Kap. 9.2.5"

#: Die Teilfaktoren des Bodens und seine Raumlast.
_TABELLE_1 = "SIA 267:2013, 5.3.2.2, Tabelle 1"

#: Der Widerstandsbeiwert beider Widerstände, Grundbruch und Gleiten.
REFERENZ_GAMMA_R = "SIA 267:2013, 8.5.2.1, (29), (30)"


#: Je Kennwert der Festigkeit sein Wert aus dem Boden und sein Partialfaktor,
#: eine Vorgabe; welche gelten, sagt das Verhalten
#: (:attr:`~opencivil.geotechnik.verhalten.Verhalten.festigkeiten`).
_FESTIGKEIT = {
    "phi_k": (Feld("phi_k", r"\varphi'_k", GRAD, T("Reibungswinkel, charakteristisch"), 1),
              Feld("gamma_phi", r"\gamma_{\varphi}", EINHEITSLOS,
                   T("Partialfaktor des Reibungswinkels"), 2, _TABELLE_1,
                   beschriftung=T("Partialfaktor"), schritt=0.05)),
    "c_k": (Feld("c_k", "c'_k", KPA, T("Kohäsion, charakteristisch"), 1),
            Feld("gamma_c", r"\gamma_c", EINHEITSLOS, T("Partialfaktor der Kohäsion"), 2,
                 _TABELLE_1, beschriftung=T("Partialfaktor"), schritt=0.05,
                 hinweis=T("die Kohäsion zählt nur, wo sie dauerhaft wirkt ({stelle})",
                           stelle=normstelle("SIA 267:2013, 8.5.1.6")))),
    "s_u": (Feld("s_u", "s_{u,k}", KPA, T("Undrainierte Scherfestigkeit, charakteristisch"), 1),
            Feld("gamma_cu", r"\gamma_{cu}", EINHEITSLOS,
                 T("Partialfaktor der undrainierten Scherfestigkeit"), 2, _TABELLE_1,
                 beschriftung=T("Partialfaktor"), schritt=0.05)),
}


def _boden(verhalten: Verhalten) -> Tuple[Feld, ...]:
    """
    Je Verhalten die Partialfaktoren seiner Festigkeit; was nicht gilt,
    steht weder in der Herleitung noch in der Maske (Benutzer, 2026-11-19).
    Die Zahlen des Bodens selbst kommen aus ihm (:func:`bodenwerte`), das
    Wasser ist ein Material (:mod:`opencivil.geotechnik.wasser`); es zählt
    nur drainiert, über γ' -- undrainiert gelten totale Spannungen.
    """
    return tuple(_FESTIGKEIT[feld][1] for feld in verhalten.festigkeiten)


#: Die Raumlasten des Bodens, über dem Grundwasser und darunter.
_GAMMA = Feld("gamma", r"\gamma", KN_PRO_M3, T("Raumlast des Bodens, ohne Partialfaktor"), 1,
              _TABELLE_1)
_GAMMA_G = Feld("gamma_g", r"\gamma_g", KN_PRO_M3,
                T("Raumlast des Bodens unter dem Grundwasser, gesättigt"), 1, _TABELLE_1)


def bodenwerte(verhalten: Verhalten) -> Tuple[Feld, ...]:
    """
    Die Zahlen des Bodens, die der Grundbruch je Verhalten liest -- aus dem
    gewaehlten Boden (:class:`~opencivil.geotechnik.boden.Bodenwert`), im
    Kasten «Boden» vor den Partialfaktoren. Die gesaettigte Raumlast nur
    drainiert: undrainiert zaehlen totale Spannungen, mit gamma.
    """
    festigkeit = tuple(_FESTIGKEIT[feld][0] for feld in verhalten.festigkeiten)
    if verhalten is Verhalten.DRAINIERT:
        return (*festigkeit, _GAMMA, _GAMMA_G)
    return (*festigkeit, _GAMMA)


#: Die Vorgaben des Grundbruchs, je Kasten der Herleitung und Karte der Maske
#: (:mod:`opencivil.core.vorgaben`). Die Sohlreibung hängt am Reibungswinkel:
#: undrainiert gilt sie nicht. Im Kasten «Boden» stehen dazu, vor den
#: Partialfaktoren, die Zahlen des Bodens (:func:`bodenwerte`).
VORGABEN = (
    Gruppe(T("Boden"), _boden, nach=("verhalten",)),
    Gruppe(T("Fundament"), lambda: (
        Feld("b", "b", M, T("Breite des Fundaments"), 2, beschriftung=T("Breite"), schritt=0.1,
             hinweis=T("die kürzere Seite")),
        Feld("L", "L", M, T("Länge des Fundaments"), 2, beschriftung=T("Länge"), schritt=0.1),
        Feld("t", "t", M, T("Tiefe der Sohle unter Terrain"), 2, beschriftung=T("Tiefe der Sohle"),
             schritt=0.1, hinweis=T("Oberkante Terrain bis Unterkante Fundament")),
        Feld("alpha", r"\alpha", GRAD, T("Neigung der Sohle"), 1, beschriftung=T("Sohlneigung"),
             hinweis=T("positiv, wenn die Sohle in Richtung von T ansteigt")),
    )),
    Gruppe(T("Gelände und Grundwasser"), lambda: (
        Feld("t1", "t_1", M, T("Tiefe des höchsten Grundwasserspiegels unter Terrain"), 2,
             "SIA 267:2013, 4.2.2.3", beschriftung=T("Grundwasser"), schritt=0.1),
        Feld("beta", r"\beta", GRAD, T("Neigung des Geländes"), 1, beschriftung=T("Geländeneigung"),
             hinweis=T("positiv, wenn das Gelände auf der Seite von T abfällt")),
        Feld("q_Ed", "q_{Ed}", KPA, T("Dauernde Auflast neben dem Fundament"), 1, KAP_AUFLAST,
             beschriftung=T("Auflast neben dem Fundament"),
             hinweis=T("auf beiden Seiten mindestens über L_Gl; sie wirkt günstig")),
    )),
    Gruppe(T("Sohlreibung"), lambda verhalten: (
        Feld("delta_faktor", r"k_{\delta}", EINHEITSLOS,
             T("Sohlreibungswinkel im Verhältnis zum Reibungswinkel, δ_k/φ'_k"), 2,
             "SIA 267:2013, 8.4.1.1", beschriftung=T("Reibung der Sohle"), schritt=0.05,
             hinweis=T("1 bei rauer Sohle mit dem Bruch im Boden, ½ bis ⅔ bei glatter mit dem "
                       "Bruch in der Fuge; δ_k höchstens 35°")),
    ) if verhalten is Verhalten.DRAINIERT else (), nach=("verhalten",)),
    # Eine eigene Kachel wie der Nachweis der Böschung: γ_R ändert beide
    # Widerstände um bis zu 17 % und soll auf der Kachel stehen.
    Gruppe(T("Nachweis"), lambda: (
        Feld("gamma_R", r"\gamma_R", EINHEITSLOS, T("Widerstandsbeiwert des Grundbruchs und des "
                                                    "Gleitens"), 2, REFERENZ_GAMMA_R,
             beschriftung=T("Widerstandsbeiwert"), schritt=0.05,
             hinweis=T("teilt den Grundbruch- und den Gleitwiderstand; in der Regel 1.0 bis 1.2, "
                       "1.0 nur bei bewährten, zuverlässigen Verfahren")),
    )),
)

#: Steht in der Herleitung, wo γ_R = 1.0 gewählt ist: die Norm lässt das nur
#: bei bewährten Verfahren zu, und die Formel des Buches ist eine Näherung.
MIT_GAMMA_R_EINS = (
    T("γ_R = 1.0: SIA 267:2013 lässt das nur bei bewährten, zuverlässigen Verfahren zu (8.5.2.1),"
      " sonst gilt bis 1.2. Die Tragfähigkeitsformel nennt das Buch eine Näherung (Kap. 9.2.9)."))


@dataclass
class Fundament(Rechenobjekt):
    """
    Ein Flachfundament auf seinem Baugrund: die Eingaben als Vorgaben im
    Rechenwerk, die Zahlen des Bodens aus ihm, dazu die Bemessungswerte --
    drainiert phi_eff, c_eff und gamma', undrainiert s_u,d.

    ``b`` ist die Breite, die kürzere Seite, ``L`` die Länge; ein
    Streifenfundament ist ein sehr langes. ``boden`` ist der Boden, ein
    Material; ``wasser`` das Grundwasser, eine Flüssigkeit -- nur
    drainiert, sonst ``None``.
    """

    WAS = T("Grundbruch")

    name: str
    verhalten: Verhalten
    boden: Baustoff
    gamma_phi: Groesse
    gamma_c: Groesse
    gamma_cu: Groesse
    wasser: Optional[Baustoff]
    q_Ed: Groesse
    b: Groesse
    L: Groesse
    t1: Groesse
    t: Groesse
    alpha: Groesse
    beta: Groesse
    delta_faktor: Groesse
    gamma_R: Groesse
    praefix: str

    definitionen: Dict[str, WertDef] = field(default_factory=dict, init=False)
    berechnungen: List[Berechnung] = field(default_factory=list, init=False)

    def __post_init__(self) -> None:
        self.id = self.praefix
        self._aufbauen()

    @property
    def abschnitt(self) -> Abschnitt:
        """Ueberschrift, unter der das Fundament in der Herleitung steht."""
        return Abschnitt(T("Grundbruch: {name}", name=self.name), self.id, thema=T("Fundament"))

    def _def(self, kurzname: str, symbol: str, einheit, beschreibung: str,
             stellen: int = 2, referenz: str = "") -> WertDef:
        d = WertDef(id=f"{self.id}.{kurzname}", symbol=symbol, einheit=einheit,
                    beschreibung=beschreibung, referenz=referenz, stellen=stellen)
        self.definitionen[kurzname] = d
        return d

    def _aufbauen(self) -> None:
        abschnitt = self.abschnitt
        drainiert = self.verhalten is Verhalten.DRAINIERT
        # Je Gruppe ein Kasten in der Herleitung -- wie die Abmessungen der Platte;
        # im Kasten «Boden» zuerst, was aus dem Boden kommt.
        boden = VORGABEN[0].titel
        for f in bodenwerte(self.verhalten):
            wert = Bodenwert(f, self.id, abschnitt, boden, self.boden)
            self.definitionen[f.kurz] = wert.ausgabe
            self.berechnungen.append(wert)
        for gruppe in VORGABEN:
            for f in gruppe.fuer(self):
                d, vorgabe = f.vorgabe(self.id, abschnitt, gruppe.titel, getattr(self, f.kurz))
                self.definitionen[f.kurz] = d
                self.berechnungen.append(vorgabe)

        if not drainiert:
            d_s = self._def("s_u_d", "s_{u,d}", KPA, T("Undrainierte Scherfestigkeit, "
                                                       "Bemessungswert"), 1,
                            "SIA 267:2013, 5.3.2.1, (5)")
            self.berechnungen.append(Formel(
                id=d_s.id, ausgabe=d_s, abschnitt=abschnitt,
                eingaben={"s_u": self.id_von("s_u"), "gamma_cu": self.id_von("gamma_cu")},
                vorlage=r"\frac{@s_u}{@gamma_cu}", funktion=_s_u_d,
                name="Bemessungswert der undrainierten Scherfestigkeit"))
            return
        assert self.wasser is not None, "Drainiert braucht das Fundament sein Grundwasser."
        d_w, gamma_w = raumlast(self.id, abschnitt, self.wasser)
        self.definitionen["gamma_w"] = d_w
        self.berechnungen.append(gamma_w)
        d_phi = self._def("phi_eff", r"\varphi_{eff}", GRAD,
                          T("Reibungswinkel, Bemessungswert"), 2, "SIA 267:2013, 5.3.2.1, (5)")
        d_c = self._def("c_eff", "c_{eff}", KPA, T("Kohäsion, Bemessungswert"), 1,
                        "SIA 267:2013, 5.3.2.1, (5)")
        d_ga = self._def("gamma_auftrieb", r"\gamma'", KN_PRO_M3,
                         T("Raumlast des Bodens unter Auftrieb"), 1)
        self.berechnungen += [
            Formel(
                id=d_phi.id, ausgabe=d_phi, abschnitt=abschnitt,
                eingaben={"phi_k": self.id_von("phi_k"), "gamma_phi": self.id_von("gamma_phi")},
                vorlage=r"\arctan\left(\frac{\tan @phi_k}{@gamma_phi}\right)",
                funktion=_phi_eff, name="Bemessungswert des Reibungswinkels"),
            Formel(
                id=d_c.id, ausgabe=d_c, abschnitt=abschnitt,
                eingaben={"c_k": self.id_von("c_k"), "gamma_c": self.id_von("gamma_c")},
                vorlage=r"\frac{@c_k}{@gamma_c}",
                funktion=_c_eff, name="Bemessungswert der Kohäsion"),
            Formel(
                id=d_ga.id, ausgabe=d_ga, abschnitt=abschnitt,
                eingaben={"gamma_g": self.id_von("gamma_g"), "gamma_w": self.id_von("gamma_w")},
                vorlage=r"@gamma_g - @gamma_w",
                funktion=_gamma_auftrieb, name="Raumlast unter Auftrieb"),
        ]


def _phi_eff(phi_k: Groesse, gamma_phi: Groesse) -> Groesse:
    return Groesse.aus_si(math.atan(math.tan(phi_k.si) / gamma_phi.si), GRAD)


def _c_eff(c_k: Groesse, gamma_c: Groesse) -> Groesse:
    return Groesse.aus_si(c_k.si / gamma_c.si, KPA)


def _s_u_d(s_u: Groesse, gamma_cu: Groesse) -> Groesse:
    return Groesse.aus_si(s_u.si / gamma_cu.si, KPA)


def _gamma_auftrieb(gamma_g: Groesse, gamma_w: Groesse) -> Groesse:
    return Groesse.aus_si(gamma_g.si - gamma_w.si, KN_PRO_M3)


@dataclass(frozen=True)
class Kombination:
    """Eine Einwirkung auf das Fundament: N normal zur Sohle, T in ihrer Richtung."""

    name: str
    N_Ed: Groesse
    T_Ed: Groesse

    @property
    def kennung(self) -> str:
        return kennung_aus(self.name)


# ===========================================================================
# Was beide Nachweise teilen
# ===========================================================================


class Fundamentnachweis(Teilnachweis):
    """
    Was Grundbruch und Gleiten gemeinsam haben: je Kombination einen
    Erfüllungsgrad, die Eingänge aus dem Fundament -- je Verhalten andere --,
    Titel und Abschnitt, und wie ein Fall ausgeht (:meth:`vergleichen`).
    Vorbild ist :class:`~opencivil.pfahl.achse.Achsnachweis`.
    """

    FELD: str = ""
    """Wie der Nachweis im Aufbau und in seinen Kennungen heisst: «grundbruch»."""

    BODEN: Dict[Verhalten, Tuple[str, ...]] = {}
    """Was er je Verhalten vom Boden liest -- drainiert anderes als undrainiert."""

    MASSE: Tuple[str, ...] = ()
    """Was er sonst vom Fundament liest, unter jedem Verhalten."""

    def __init__(self, fundament: Fundament, kombinationen: Sequence[Kombination]) -> None:
        if not kombinationen:
            raise ValueError(T("Der Nachweis «{thema}» braucht mindestens eine Kombination.",
                               thema=self.THEMA))
        self.fundament = fundament
        self.kombinationen = list(kombinationen)
        basis = f"{fundament.id}.nachweis.{self.FELD}"
        self.d_ausnutzung = grade_je_fall(basis, self.kombinationen, f"eff,{self.ART}",
                                          T("Erfüllungsgrad {self.THEMA}", self=self))
        # γ_R teilt beide Widerstände (SIA 267:2013, 8.5.2.1).
        bezuege = [Eingabebezug(n, fundament.id_von(n))
                   for n in (*self.BODEN[fundament.verhalten], *self.MASSE, "gamma_R")]
        super().__init__(basis, ausgaben=list(self.d_ausnutzung.values()), bezuege=bezuege,
                         titel=verbunden((self.THEMA, fundament.name), " – "),
                         abschnitt=fundament.abschnitt)

    @staticmethod
    def geteilt(p: Protokoll, zw: Zwischenwerte, kurz: str, roh: float, vorlage: str,
                eingaben: Dict[str, Wert], gamma_R: Wert, *, titel: str, referenz: str,
                name: str) -> Wert:
        """
        Ein Widerstand ``kurz`` -- «N_Rd», «T_Rd» --, durch γ_R geteilt (SIA
        267:2013, 8.5.2.1, (29)): ``roh`` ist er ohne, in N, und ``vorlage``
        seine Formel ohne den Bruch.
        """
        R = zw.kraft(kurz, kurz.replace("_", "_{") + "}", roh / gamma_R.groesse.si, T("Widerstand"))
        p.formel(R, rf"\frac{{{vorlage}}}{{@gamma_R}}", {**eingaben, "gamma_R": gamma_R},
                 titel=titel, referenz=referenz, name=name)
        return R

    def vergleichen(self, p: Protokoll, k: Kombination, E: Wert, R: Wert,
                    namen: Tuple[str, str]) -> Tuple[Vergleich, str]:
        """
        Die Einwirkung ``E`` einer Kombination gegen den Widerstand ``R``, in
        die Herleitung geschrieben, und der Satz für die Nachweistabelle --
        «N_Rd = 812.3 kN ≥ N_Ed = 600.0 kN.»; ``namen`` sind die von E und R.
        """
        v = Vergleich(E, R)
        v.bedingung(p, T("Einwirkung gegen Widerstand"))
        v.zeile(p, self.d_ausnutzung[k.name])
        return v, (f"{namen[1]} = {R.formatiert()} kN {'≥' if v.erfuellt else '<'} "
                   f"{namen[0]} = {E.formatiert()} kN.")


# ===========================================================================
# Für die Zusammenfassung
# ===========================================================================


def angaben(fundament: Fundament, werte: Dict[str, Wert]) -> GleichungBlock:
    """
    Die Angaben über der Tabelle, aus den Werten der Lösung, wie sie
    gerechnet wurden: in der ersten Zeile der Boden mit seinen
    Bemessungswerten, in der zweiten die Masse und das Grundwasser. In einer
    Zeile wären es acht Angaben -- breiter als die Spalte.
    """
    def zeile(namen: Sequence[str]) -> str:
        return r" \qquad ".join(angabe(werte[fundament.id_von(n)]) for n in namen
                                if n in fundament.definitionen
                                and fundament.id_von(n) in werte)

    boden = zeile(("phi_eff", "c_eff", "s_u_d", "gamma", "gamma_auftrieb", "gamma_R"))
    masse = zeile(("b", "L", "t", "t1"))
    return GleichungBlock(latex=rf"\begin{{aligned}} & {boden} \\ & {masse} \end{{aligned}}",
                          titel=T("Angaben zum Fundament"))
