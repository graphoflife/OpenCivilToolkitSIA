"""
opencivil/fundament/bauteil.py -- ein Fundament aus Stahlbeton im Rechenwerk.

VERANTWORTUNG:
Was ein Einzel- oder Streifenfundament im Rechenwerk anmeldet: seine
Vorgaben (:data:`VORGABEN_EINZEL`, :data:`VORGABEN_STREIFEN`) -- Form,
Stütze oder Wand, Auflast, Bewehrung, Bodenplatte, Baugrund und die
Beiwerte --, seine Baustoffe und eine Prozedur (:class:`Fundamentrechnung`):
aus Form, Gewicht und Lastkombinationen die Kräfte an der Sohle und die
Pressungen, gerechnet und aufgeschrieben. Ihr Ergebnis ist der Befund
(:class:`Fundamentbefund`); die Nachweise (:mod:`.nachweise`) lesen ihn,
und die Kräfte an der Sohle (:class:`Sohlkraefte`) sind für Grundbruch,
Gleiten und Setzung.

DIE LASTEN (:class:`Lastkombination`):
Oben auf dem Fundament, an der Stütze oder Wand: N als Druck, die Momente
M_x und M_y und die Querkräfte V_x und V_y -- beim Streifen je Meter, ohne
y. M_x hebt die Pressung am Rand +x wie eine Last, die in +x neben der
Achse steht; V_x wirkt in +x und gibt an der Sohle V_x·h dazu. Eine
Kombination gilt der Tragsicherheit, mit Bemessungswerten, oder dem
Gebrauch.

DAS GEWICHT:
Fundament und Auflast kommen an der Sohle dazu -- der Stahlbeton mit seiner
Rohdichte und g = 10 m/s², 25 kN/m³. Je Kombination der Tragsicherheit mit
γ_G,sup = 1.35 und mit γ_G,inf = 1.0 für Grundbruch und Gleiten (SIA
267:2013, 8.5.2.4, (35)) und mit γ_G,inf = 0.90 für das Kippen, einen
Grenzzustand Typ 1 (8.5.3.6; SIA 260:2013, Tabelle 1); im Gebrauch mit 1.0.
Im Beton zählen nur die Lasten der Stütze: Gewicht und Auflast drücken
gleichmässig und heben sich mit ihrer Pressung auf.

DIE BEWEHRUNG (:class:`Bewehrung`):
Unten zwei Lagen, x und y, je Ø und Teilung über die ganze Breite (nach
Vorgabe, nicht nachgeschlagen); welche zuunterst liegt, ist eine Wahl --
beim Streifen liegt die Querbewehrung zuunterst. Oben, wo es eine gibt,
dieselbe in beiden Richtungen; ihre statische Höhe misst bis zur Mitte
beider Lagen.

EINHEITEN:
SI-Basis; der Streifen je Meter.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Dict, List, Mapping, Optional, Sequence

from opencivil.core.berechnung import Ausfuehrung, Eingabebezug, Eingaben, Prozedur, Vorgabe
from opencivil.core.einheiten import (
    EINHEITSLOS, GRAD, KN, KN_PRO_M, KN_PRO_M3, KNM, KNM_PRO_M, M, M2, M_PRO_S2, MM,
    MN_PRO_M2, Groesse,
)
from opencivil.core.protokoll import Abschnitt, Protokoll
from opencivil.core.rechenobjekt import Rechenobjekt
from opencivil.core.sprache import T, beschriftung
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.core.wahl import Wahl
from opencivil.core.wert import WertDef, kennung_aus
from opencivil.fundament.geometrie import (
    Form, Geometrie, Plattenseiten, Seiten, Stuetzenform, pruefen, quer,
)
from opencivil.fundament.pressung import Pressung, sohlpressung
from opencivil.geotechnik.boden import Bodenwert
from opencivil.material.basis import ERDBESCHLEUNIGUNG, Baustoff
from opencivil.nachweis.rissanforderung import Rissanforderung
from opencivil.nachweis.ueberdeckung import Expositionsklasse, Untergrund
from opencivil.nachweis.verankerung import Endausbildung
from opencivil.querschnitt.platte import Richtung

#: Unter welchem Thema die Herleitung in der Formelsammlung steht.
THEMA = T("Fundament")

REFERENZ_GAMMA_G = "SIA 267:2013, 8.5.2.4, (35)"
REFERENZ_GAMMA_KIPPEN = "SIA 260:2013, 4.4.3.2, Tabelle 1"

#: Die Kennwerte, die das Fundament von seinen Baustoffen liest.
BETON = ("f_ck", "f_ctm", "f_cd", "tau_cd", "E_cm", "rho_sb")
STAHL = ("f_yd", "f_yk", "E_s")


class Kombinationsart(Wahl):
    """Wofür eine Lastkombination des Fundaments gilt."""

    TRAGSICHERHEIT = "tragsicherheit"
    GEBRAUCH = "gebrauch"

    @property
    def beschriftung(self) -> str:
        return beschriftung({Kombinationsart.TRAGSICHERHEIT: T("Tragsicherheit"),
                             Kombinationsart.GEBRAUCH: T("Gebrauch")}[self])

    @property
    def erklaerung(self) -> str:
        return {Kombinationsart.TRAGSICHERHEIT: T("Mit den Bemessungswerten der Lasten: Biegung, "
                                                  "Querkraft, Durchstanzen, Kippen und die "
                                                  "Kräfte für Grundbruch und Gleiten."),
                Kombinationsart.GEBRAUCH: T("Quasi-ständig: die Resultierende im Kern und die "
                                            "Pressung für die Setzung.")}[self]


@dataclass(frozen=True)
class Lastkombination:
    """
    Was oben auf das Fundament wirkt -- siehe Dateikopf. Beim Streifen je
    Meter: N in kN/m, M_x in kNm/m, V_x in kN/m; M_y und V_y bleiben null.
    """

    name: str
    art: Kombinationsart
    N: Groesse
    M_x: Groesse = Groesse(0.0, KNM)
    M_y: Groesse = Groesse(0.0, KNM)
    V_x: Groesse = Groesse(0.0, KN)
    V_y: Groesse = Groesse(0.0, KN)

    @property
    def kennung(self) -> str:
        return kennung_aus(self.name)

    @property
    def tragsicherheit(self) -> bool:
        return self.art is Kombinationsart.TRAGSICHERHEIT


class Lastfaktor(Wahl):
    """Mit welchem Lastbeiwert das Gewicht an der Sohle steht."""

    SUP = "sup"
    INF = "inf"
    KIPPEN = "kippen"
    GEBRAUCH = "gebrauch"

    @property
    def beschriftung(self) -> str:
        return {Lastfaktor.SUP: T("ungünstig, γ_G,sup"),
                Lastfaktor.INF: T("günstig, γ_G,inf"),
                Lastfaktor.KIPPEN: T("Kippen, γ_G,inf nach Typ 1"),
                Lastfaktor.GEBRAUCH: T("Gebrauch")}[self]

    @property
    def an_der_sohle(self) -> str:
        """Der Satz vor den Kräften an der Sohle -- je Stellung ein ganzer."""
        return {Lastfaktor.SUP: T("An der Sohle, mit dem Gewicht ungünstig, γ_G,sup:"),
                Lastfaktor.INF: T("An der Sohle, mit dem Gewicht günstig, γ_G,inf:"),
                Lastfaktor.KIPPEN: T("An der Sohle, für das Kippen mit dem Gewicht günstig nach "
                                     "Typ 1, γ_G,inf:"),
                Lastfaktor.GEBRAUCH: T("An der Sohle, im Gebrauch:")}[self]

    @property
    def zeichen(self) -> str:
        return {Lastfaktor.SUP: r"\gamma_{G,sup}", Lastfaktor.INF: r"\gamma_{G,inf}",
                Lastfaktor.KIPPEN: r"\gamma_{G,inf,1}", Lastfaktor.GEBRAUCH: "1.0"}[self]

    @property
    def feld(self) -> Optional[str]:
        """Das Feld, aus dem der Beiwert kommt -- im Gebrauch keines."""
        return {Lastfaktor.SUP: "gamma_G_sup", Lastfaktor.INF: "gamma_G_inf",
                Lastfaktor.KIPPEN: "gamma_G_kipp", Lastfaktor.GEBRAUCH: None}[self]


#: Mit welchen Beiwerten das Gewicht je Art der Kombination an der Sohle steht.
FAKTOREN = {Kombinationsart.TRAGSICHERHEIT: (Lastfaktor.SUP, Lastfaktor.INF, Lastfaktor.KIPPEN),
            Kombinationsart.GEBRAUCH: (Lastfaktor.GEBRAUCH,)}


# ===========================================================================
# Die Vorgaben
# ===========================================================================


def _form(form: Form, seiten: Seiten, streifen: bool) -> List[Feld]:
    """Die Masse der Form -- je Form, was sie braucht."""
    if streifen:
        felder = [Feld("B_x", "B", M, T("Breite der Sohle"), 2, beschriftung=T("Breite"),
                       schritt=0.05)]
    else:
        felder = [Feld("B_x", "B_x", M, T("Länge der Sohle in x"), 2, beschriftung=T("Länge x"),
                       schritt=0.05),
                  Feld("B_y", "B_y", M, T("Länge der Sohle in y"), 2, beschriftung=T("Länge y"),
                       schritt=0.05)]
    felder.append(Feld("h", "h", M, T("Höhe des Fundaments an der Stütze oder Wand"), 2,
                       beschriftung=T("Höhe"), schritt=0.05,
                       hinweis=T("von der Sohle bis zur Oberkante")))
    if form is Form.ANZUG:
        felder += [Feld("h_R", "h_R", M, T("Höhe am Rand"), 2, beschriftung=T("Höhe am Rand"),
                        schritt=0.05),
                   Feld("a_A", "a_A", M, T("Ebener Absatz um die Stütze oder Wand"), 2,
                        beschriftung=T("Absatz"), schritt=0.05,
                        hinweis=T("wo die Oberseite zu fallen beginnt, vom Rand der Stütze aus"))]
    if form is Form.TROG or (form is Form.VERTIEFUNG and seiten is Seiten.GENEIGT):
        felder.append(Feld("alpha", r"\alpha", GRAD, T("Neigung der Seiten gegen die Waagrechte"),
                           1, beschriftung=T("Neigung"), schritt=5))
    if form is Form.VERTIEFUNG:
        felder.append(Feld("h_P", "h_P", M, T("Dicke der Bodenplatte"), 2,
                           beschriftung=T("Dicke der Bodenplatte"), schritt=0.05))
    return felder


def _stuetze(stuetzenform: Stuetzenform) -> List[Feld]:
    if stuetzenform is Stuetzenform.RUND:
        return [Feld("D", "D", M, T("Durchmesser der Stütze"), 2, beschriftung=T("Durchmesser"),
                     schritt=0.05)]
    return [Feld("c_x", "c_x", M, T("Breite der Stütze in x"), 2, beschriftung=T("Breite x"),
                 schritt=0.05),
            Feld("c_y", "c_y", M, T("Breite der Stütze in y"), 2, beschriftung=T("Breite y"),
                 schritt=0.05)]


def _wand() -> List[Feld]:
    return [Feld("c_x", "c", M, T("Dicke der Wand"), 2, beschriftung=T("Dicke"), schritt=0.05)]


def _auflast() -> List[Feld]:
    return [Feld("gamma_A", r"\gamma_A", KN_PRO_M3, T("Raumlast der Auflast"), 1,
                 beschriftung=T("Raumlast"), schritt=0.5),
            Feld("h_A", "h_A", M, T("Höhe der Auflast über dem Fundament"), 2,
                 beschriftung=T("Höhe"), schritt=0.05,
                 hinweis=T("über der Oberkante an der Stütze; 0 ohne Auflast"))]


def _bewehrung(oben: bool, streifen: bool) -> List[Feld]:
    if streifen:
        unten = [Feld("phi_x", r"\varnothing_x", MM, T("Durchmesser der Querbewehrung unten"), 0,
                      beschriftung=T("Ø quer"), schritt=2),
                 Feld("s_x", "s_x", MM, T("Teilung der Querbewehrung unten"), 0,
                      beschriftung=T("Teilung quer"), schritt=10),
                 Feld("phi_y", r"\varnothing_y", MM, T("Durchmesser der Längsbewehrung unten"), 0,
                      beschriftung=T("Ø längs"), schritt=2),
                 Feld("s_y", "s_y", MM, T("Teilung der Längsbewehrung unten"), 0,
                      beschriftung=T("Teilung längs"), schritt=10)]
    else:
        unten = [Feld("phi_x", r"\varnothing_x", MM, T("Durchmesser der Bewehrung unten in x"), 0,
                      beschriftung=T("Ø x"), schritt=2),
                 Feld("s_x", "s_x", MM, T("Teilung der Bewehrung unten in x"), 0,
                      beschriftung=T("Teilung x"), schritt=10),
                 Feld("phi_y", r"\varnothing_y", MM, T("Durchmesser der Bewehrung unten in y"), 0,
                      beschriftung=T("Ø y"), schritt=2),
                 Feld("s_y", "s_y", MM, T("Teilung der Bewehrung unten in y"), 0,
                      beschriftung=T("Teilung y"), schritt=10)]
    felder = [Feld("c_u", "c_u", MM, T("Überdeckung unten"), 0, beschriftung=T("Überdeckung unten"),
                   schritt=5),
              Feld("c_R", "c_R", MM, T("Überdeckung am Rand, vor den Stabenden"), 0,
                   beschriftung=T("Überdeckung seitlich"), schritt=5),
              *unten]
    if oben:
        felder += [Feld("c_o", "c_o", MM, T("Überdeckung oben"), 0,
                        beschriftung=T("Überdeckung oben"), schritt=5),
                   Feld("phi_o", r"\varnothing_o", MM, T("Durchmesser der Bewehrung oben"), 0,
                        beschriftung=T("Ø oben"), schritt=2,
                        hinweis=T("in beiden Richtungen derselbe")),
                   Feld("s_o", "s_o", MM, T("Teilung der Bewehrung oben"), 0,
                        beschriftung=T("Teilung oben"), schritt=10)]
    return felder


def _bodenplatte(form: Form, streifen: bool) -> List[Feld]:
    if form is not Form.VERTIEFUNG:
        return []
    einzug = (Feld("b_E", "b_E", M, T("Einzugsbreite der Bodenplatte"), 2,
                   beschriftung=T("Einzugsbreite"), schritt=0.1,
                   hinweis=T("über diese Breite verteilt sich die Last gleichmässig"))
              if streifen else
              Feld("A_E", "A_E", M2, T("Einzugsfläche der Bodenplatte"), 2,
                   beschriftung=T("Einzugsfläche"), schritt=0.5,
                   hinweis=T("über diese Fläche verteilt sich die Last gleichmässig")))
    return [Feld("phi_P", r"\varnothing_P", MM, T("Durchmesser der Bewehrung unten in der "
                                                  "Bodenplatte"), 0,
                 beschriftung=T("Ø Bodenplatte"), schritt=2), einzug]


def _baugrund() -> List[Feld]:
    return [Feld("M_E", "M_E", MN_PRO_M2, T("Zusammendrückungsmodul des Baugrunds"), 0,
                 "Kap. 11.3", beschriftung=T("Zusammendrückungsmodul"), schritt=5,
                 hinweis=T("für die Steifigkeit des Fundaments gegenüber dem Boden"))]


def _beiwerte() -> List[Feld]:
    return [Feld("gamma_G_sup", r"\gamma_{G,sup}", EINHEITSLOS,
                 T("Lastbeiwert des Gewichts, ungünstig"), 2, "SIA 260:2013, Tabelle 1",
                 beschriftung=T("γ_G,sup"), schritt=0.05),
            Feld("gamma_G_inf", r"\gamma_{G,inf}", EINHEITSLOS,
                 T("Lastbeiwert des Gewichts, günstig, für Grundbruch und Gleiten"), 2,
                 REFERENZ_GAMMA_G, beschriftung=T("γ_G,inf"), schritt=0.05),
            Feld("gamma_G_kipp", r"\gamma_{G,inf,1}", EINHEITSLOS,
                 T("Lastbeiwert des Gewichts, günstig, für das Kippen"), 2,
                 REFERENZ_GAMMA_KIPPEN, beschriftung=T("γ_G,inf Kippen"), schritt=0.05,
                 hinweis=T("Grenzzustand Typ 1")),
            Feld("D_max", "D_{max}", MM, T("Grösstkorn"), 0, beschriftung=T("Grösstkorn"),
                 schritt=1)]


#: Der Baugrund unter der Sohle: M_E, für die Steifigkeit. In der App
#: kommt die Zahl aus dem Boden der Schicht unter der Sohle, nicht aus einem
#: Feld (:mod:`opencivil.projekt.fundament`) -- darum für sich.
BAUGRUND = Gruppe(T("Baugrund"), _baugrund)

#: Die Vorgaben des Einzelfundaments, je Kasten der Herleitung und Karte der Maske.
VORGABEN_EINZEL = (
    Gruppe(T("Form"), lambda form, seiten: _form(form, seiten, False), nach=("form", "seiten")),
    Gruppe(T("Stütze"), _stuetze, nach=("stuetzenform",)),
    Gruppe(T("Auflast"), _auflast),
    Gruppe(T("Bewehrung"), lambda oben: _bewehrung(oben, False), nach=("oben",),
           stellungen=(("oben", (False, True)),)),
    Gruppe(T("Bodenplatte"), lambda form: _bodenplatte(form, False), nach=("form",)),
    BAUGRUND,
    Gruppe(T("Beiwerte"), _beiwerte),
)

#: Die Vorgaben des Streifenfundaments, je Meter.
VORGABEN_STREIFEN = (
    Gruppe(T("Form"), lambda form, seiten: _form(form, seiten, True), nach=("form", "seiten")),
    Gruppe(T("Wand"), _wand),
    Gruppe(T("Auflast"), _auflast),
    Gruppe(T("Bewehrung"), lambda oben: _bewehrung(oben, True), nach=("oben",),
           stellungen=(("oben", (False, True)),)),
    Gruppe(T("Bodenplatte"), lambda form: _bodenplatte(form, True), nach=("form",)),
    BAUGRUND,
    Gruppe(T("Beiwerte"), _beiwerte),
)


# ===========================================================================
# Der Befund
# ===========================================================================


@dataclass(frozen=True)
class Bewehrung:
    """Die Bewehrung in m -- siehe Dateikopf. ``a_s`` je Meter Breite, in m²/m."""

    phi: Dict[Richtung, float]
    s: Dict[Richtung, float]
    zuunterst: Richtung
    c_u: float
    c_R: float
    oben: bool = False
    phi_o: float = 0.0
    s_o: float = 0.0
    c_o: float = 0.0

    def a_s(self, r: Richtung) -> float:
        return math.pi * self.phi[r] ** 2 / 4.0 / self.s[r]

    @property
    def a_s_oben(self) -> float:
        return math.pi * self.phi_o ** 2 / 4.0 / self.s_o if self.oben else 0.0

    def davor(self, r: Richtung) -> float:
        """Der Durchmesser der Lage, die unter der Lage ``r`` liegt -- null, wo sie zuunterst liegt."""
        return 0.0 if self.zuunterst is r else self.phi[quer(r)]

    def d(self, r: Richtung, h_s: float) -> float:
        """Die statische Höhe der unteren Lage ``r`` bei der Höhe ``h_s``."""
        return h_s - self.c_u - self.davor(r) - self.phi[r] / 2.0

    def d_mittel(self, h_s: float) -> float:
        """Bis zur Mitte beider unteren Lagen (SIA 262:2025, 4.3.6.2.1)."""
        return 0.5 * (self.d(Richtung.X, h_s) + self.d(Richtung.Y, h_s))

    def d_oben(self, h_s: float) -> float:
        """Die statische Höhe der oberen Bewehrung: bis zur Mitte ihrer beiden Lagen."""
        return h_s - self.c_o - self.phi_o


@dataclass(frozen=True)
class Sohlkraefte:
    """
    Was an der Sohle wirkt, für Grundbruch, Gleiten und Setzung: N mit dem
    Gewicht, die Momente um die Mitte der Sohle und die Kräfte in ihr, in
    N und Nm -- beim Streifen je Meter. ``e_x``, ``e_y`` die Ausmitten;
    ``sigma_m`` die mittlere Pressung, im Gebrauch die der Setzung.
    """

    kombination: str
    art: Kombinationsart
    faktor: Lastfaktor
    gamma_G: float
    N: float
    M_x: float
    M_y: float
    T_x: float
    T_y: float
    B_x: float
    B_y: float

    @property
    def e_x(self) -> Optional[float]:
        return self.M_x / self.N if self.N > 0.0 else None

    @property
    def e_y(self) -> Optional[float]:
        return self.M_y / self.N if self.N > 0.0 else None

    @property
    def sigma_m(self) -> float:
        return self.N / (self.B_x * self.B_y)


@dataclass
class Lastfall:
    """Eine Lastkombination, wie die Prozedur sie an der Sohle findet."""

    kombination: Lastkombination
    N: float
    """Die Last der Stütze, N."""
    M_x: float
    """Ihr Moment an der Sohle, M_x + V_x·h, in Nm."""
    M_y: float
    beton: Optional[Pressung]
    """Die Pressung aus den Lasten der Stütze -- die des Betons."""
    sohle: Dict[Lastfaktor, Sohlkraefte] = field(default_factory=dict)
    pressungen: Dict[Lastfaktor, Optional[Pressung]] = field(default_factory=dict)

    @property
    def name(self) -> str:
        return self.kombination.name

    @property
    def kennung(self) -> str:
        return self.kombination.kennung


@dataclass
class Fundamentbefund:
    """Was die Prozedur findet: Form, Bewehrung, Gewicht und je Kombination die Sohle."""

    geometrie: Geometrie
    bewehrung: Bewehrung
    meldungen: List[str] = field(default_factory=list)
    """Was an der Form nicht stimmt -- dann rechnet nichts weiter."""
    V_F: float = 0.0
    G_F: float = 0.0
    V_A: float = 0.0
    G_A: float = 0.0
    M_G: float = 0.0
    """Das Moment des Gewichts um die Mitte der Sohle, ohne Beiwert -- null, wo es mittig liegt."""
    faelle: List[Lastfall] = field(default_factory=list)

    @property
    def bereit(self) -> bool:
        return not self.meldungen

    @property
    def G(self) -> float:
        """Fundament und Auflast, ohne Beiwert."""
        return self.G_F + self.G_A

    @property
    def sohlkraefte(self) -> List[Sohlkraefte]:
        """Alle Kräfte an der Sohle, je Kombination und Beiwert -- für die Geotechnik."""
        return [s for f in self.faelle for s in f.sohle.values()]

    def fall(self, name: str) -> Lastfall:
        return next(f for f in self.faelle if f.name == name)


# ===========================================================================
# Das Bauteil
# ===========================================================================


class Fundamentrechnung(Prozedur):
    """Form, Gewicht, Kräfte an der Sohle und Pressungen, gerechnet und aufgeschrieben."""

    def __init__(self, fundament: "Betonfundament", **kwargs) -> None:
        super().__init__(**kwargs)
        self.fundament = fundament

    def rechne(self, e: Eingaben, p: Protokoll) -> Ausfuehrung:
        return Ausfuehrung({}, befund=self.fundament.rechnen_und_schreiben(e, p))


class Betonfundament(Rechenobjekt):
    """
    Ein Fundament aus Stahlbeton, fertig für das Rechenwerk -- Einzel- oder
    Streifenfundament. ``vorgaben`` je Feld der Vorgaben seine Zahl, wie
    sie eingegeben ist; ``kombinationen`` die Lasten. Mit ``boden`` kommt
    der Baugrund (:data:`BAUGRUND`, M_E) aus diesem Boden statt aus
    ``vorgaben``: so rechnet die App mit dem Boden unter der Sohle
    (:mod:`opencivil.projekt.aufbau.fundament`).
    """

    STREIFEN = False
    WAS = T("Einzelfundament")

    def __init__(self, *, name: str, kennung: str, praefix: str, form: Form, beton: Baustoff,
                 stahl: Baustoff, vorgaben: Mapping[str, Groesse],
                 kombinationen: Sequence[Lastkombination],
                 stuetzenform: Stuetzenform = Stuetzenform.RECHTECK,
                 seiten: Seiten = Seiten.GENEIGT,
                 plattenseiten: Plattenseiten = Plattenseiten.BEIDE,
                 zuunterst: Richtung = Richtung.X, oben: bool = False,
                 untergrund: Untergrund = Untergrund.SAUBERKEITSSCHICHT,
                 expositionsklasse: Expositionsklasse = Expositionsklasse.XC2,
                 endausbildung: Endausbildung = Endausbildung.AUFGEBOGEN,
                 rissanforderung: Rissanforderung = Rissanforderung.NORMAL,
                 boden: Optional[Baustoff] = None) -> None:
        self.name = name
        self.kennung = kennung
        self.id = praefix
        self.form = form
        self.streifen = self.STREIFEN
        self.stuetzenform = Stuetzenform.RECHTECK if self.STREIFEN else stuetzenform
        self.seiten = seiten
        self.plattenseiten = plattenseiten
        self.zuunterst = Richtung.X if self.STREIFEN else zuunterst
        self.oben = oben
        self.untergrund = untergrund
        self.expositionsklasse = expositionsklasse
        self.endausbildung = endausbildung
        self.rissanforderung = rissanforderung
        self.beton, self.stahl, self.boden = beton, stahl, boden
        self.kombinationen = list(kombinationen)
        self.definitionen: Dict[str, WertDef] = {}
        self.berechnungen = []
        abschnitt = self.abschnitt
        for gruppe in self.vorgabengruppen():
            for f in gruppe.fuer(self):
                if boden is not None and gruppe is BAUGRUND:
                    wert = Bodenwert(f, self.id, abschnitt, gruppe.titel, boden)
                    self.definitionen[f.kurz] = wert.ausgabe
                    self.berechnungen.append(wert)
                    continue
                d, vorgabe = f.vorgabe(self.id, abschnitt, gruppe.titel, vorgaben[f.kurz])
                self.definitionen[f.kurz] = d
                self.berechnungen.append(vorgabe)
        g = self.definitionen["g"] = WertDef(id=f"{self.id}.g", symbol="g", einheit=M_PRO_S2,
                                             beschreibung=T("Erdbeschleunigung"), stellen=0)
        self.berechnungen.append(Vorgabe(
            id=g.id, ausgabe=g, groesse=ERDBESCHLEUNIGUNG, abschnitt=abschnitt,
            titel=T("Erdbeschleunigung für das Eigengewicht (nach Vorgabe des Benutzers)")))
        self.rechnung = Fundamentrechnung(
            self, id=f"{self.id}.rechnung", ausgaben=[], bezuege=self.bezuege(),
            titel=self.WAS, abschnitt=abschnitt)
        """Die Prozedur, die das Fundament rechnet -- ihr Befund ist der :class:`Fundamentbefund`."""
        self.berechnungen.append(self.rechnung)

    @classmethod
    def vorgabengruppen(cls) -> Sequence[Gruppe]:
        return VORGABEN_STREIFEN if cls.STREIFEN else VORGABEN_EINZEL

    @property
    def baustoffe(self) -> Sequence[Baustoff]:
        return (self.beton, self.stahl) if self.boden is None else (self.beton, self.stahl,
                                                                    self.boden)

    @property
    def abschnitt(self) -> Abschnitt:
        return Abschnitt(T("{was}: {name}", was=self.WAS, name=self.name), self.id, thema=THEMA)

    @property
    def platte_minus(self) -> bool:
        return not (self.STREIFEN and self.plattenseiten is Plattenseiten.EINE)

    def bezuege(self) -> List[Eingabebezug]:
        """Was die Rechnung und die Nachweise lesen: alle Vorgaben und die Kennwerte."""
        return [*(Eingabebezug(k, d.id) for k, d in self.definitionen.items()),
                *(Eingabebezug(k, self.beton.id_von(k)) for k in BETON),
                *(Eingabebezug(k, self.stahl.id_von(k)) for k in STAHL)]

    def ziele(self) -> List[str]:
        return [self.rechnung.id]

    # -- Aus den Eingaben ---------------------------------------------------

    def geometrie(self, e: Eingaben) -> Geometrie:
        def zahl(kurz: str, sonst: float = 0.0) -> float:
            return e.g(kurz).si if e.hat(kurz) else sonst

        rund = self.stuetzenform is Stuetzenform.RUND
        c_x = zahl("D") if rund else zahl("c_x")
        return Geometrie(
            form=self.form, B_x=zahl("B_x"), B_y=1.0 if self.STREIFEN else zahl("B_y"),
            h=zahl("h"), c_x=c_x, c_y=1.0 if self.STREIFEN else (c_x if rund else zahl("c_y")),
            rund=rund, streifen=self.STREIFEN, h_R=zahl("h_R"), a_A=zahl("a_A"),
            alpha=zahl("alpha", math.pi / 2.0), h_P=zahl("h_P"),
            platte_minus=self.platte_minus, platte_plus=True)

    def bewehrung(self, e: Eingaben) -> Bewehrung:
        def zahl(kurz: str) -> float:
            return e.g(kurz).si if e.hat(kurz) else 0.0

        return Bewehrung(
            phi={Richtung.X: zahl("phi_x"), Richtung.Y: zahl("phi_y")},
            s={Richtung.X: zahl("s_x"), Richtung.Y: zahl("s_y")},
            zuunterst=self.zuunterst, c_u=zahl("c_u"), c_R=zahl("c_R"), oben=self.oben,
            phi_o=zahl("phi_o"), s_o=zahl("s_o"), c_o=zahl("c_o"))

    def rechnen_und_schreiben(self, e: Eingaben, p: Protokoll) -> Fundamentbefund:
        """Die Form geprüft, Gewicht und Sohle gerechnet, die Herleitung geschrieben."""
        from opencivil.fundament import herleitung

        g = self.geometrie(e)
        befund = Fundamentbefund(g, self.bewehrung(e), meldungen=pruefen(g))
        if not befund.bereit:
            for satz in befund.meldungen:
                p.hinweis(satz)
            return befund
        rho_g = e.g("rho_sb").si * e.g("g").si
        befund.V_F = g.volumen
        befund.G_F = rho_g * befund.V_F
        h_A = e.g("h_A").si
        befund.V_A = g.auflastvolumen(h_A)
        befund.G_A = e.g("gamma_A").si * befund.V_A
        befund.M_G = rho_g * g.volumen_moment_x + e.g("gamma_A").si * g.auflast_moment_x(h_A)
        for k in self.kombinationen:
            N = k.N.si
            M_x = k.M_x.si + k.V_x.si * g.h
            M_y = 0.0 if self.STREIFEN else k.M_y.si + k.V_y.si * g.h
            fall = Lastfall(k, N, M_x, M_y, sohlpressung(N, M_x, M_y, g.B_x, g.B_y))
            for faktor in FAKTOREN[k.art]:
                gamma = 1.0 if faktor.feld is None else e.g(faktor.feld).si
                s = Sohlkraefte(k.name, k.art, faktor, gamma, N + gamma * befund.G,
                                M_x + gamma * befund.M_G, M_y, k.V_x.si,
                                0.0 if self.STREIFEN else k.V_y.si, g.B_x, g.B_y)
                fall.sohle[faktor] = s
                fall.pressungen[faktor] = sohlpressung(s.N, s.M_x, s.M_y, g.B_x, g.B_y)
            befund.faelle.append(fall)
        herleitung.rechnung_schreiben(self, befund, e, p)
        return befund


class Einzelfundament(Betonfundament):
    """Ein Einzelfundament unter einer Stütze."""

    STREIFEN = False
    WAS = T("Einzelfundament")


class Streifenfundament(Betonfundament):
    """Ein Streifenfundament unter einer Wand, je Meter."""

    STREIFEN = True
    WAS = T("Streifenfundament")


#: Die Einheiten der Lasten je Art: beim Streifen je Meter.
EINHEITEN_DER_LASTEN = {False: (KN, KNM), True: (KN_PRO_M, KNM_PRO_M)}
