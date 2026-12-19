"""
opencivil/projekt/fundament.py -- Einzel- und Streifenfundamente, wie die Oberflaeche sie beschreibt.

VERANTWORTUNG:
Der :class:`EinzelfundamentEintrag` und der :class:`StreifenfundamentEintrag`
als speicherbare Datenklassen: Beton und Betonstahl, die Form mit ihren
Massen, Stuetze oder Wand, Auflast und Bewehrung -- die Vorgaben des Kerns
(:mod:`opencivil.fundament.bauteil`), Feld fuer Feld unter demselben Namen --,
dazu der Baugrund: die Schichten ab Terrain, je mit Boden und Dicke, das
Grundwasser und die Tiefe der Sohle, die Beiwerte des Grundbruchs und s_zul
der Setzung, und die Kombinationen, je der Tragsicherheit oder dem Gebrauch.
Gerechnet wird in :mod:`opencivil.fundament`; wie daraus Grundbruch und
Setzung werden, steht in :mod:`opencivil.projekt.aufbau.fundament`.

DIE GEBUNDENEN EINTRAEGE:
Je Fundament ein Grundbruch und je Kombination des Gebrauchs eine Setzung,
in den Apps Grundbruch und Setzung (Benutzer, 2026-12-18). Gespeichert
werden sie nicht: sie entstehen bei jedem Aufbau neu aus dem Fundament und
sind darum nie veraltet. Ihre Kennungen vergibt das Fundament einmal, und
sie bleiben (:meth:`Fundamenteintrag.gebundene_vergeben`): ``grundbruch`` am
Fundament, ``setzung`` an jeder Kombination -- auch an einer der
Tragsicherheit, damit ein Wechsel zum Gebrauch keine neue braucht.

DER BAUGRUND:
Die Schichten liegen vom Terrain an untereinander, wie bei der Böschung und
dem Pfahl; die Sohle liegt in der Tiefe t. Was darunter liegt, ist der
Baugrund des Grundbruchs -- der Boden der Schicht unter der Sohle -- und der
Setzung, ab der Sohle; sein M_E gilt für die Steifigkeit. Das Grundwasser
steht in der Tiefe t_1 unter Terrain, wie beim Grundbruch: am höchsten
möglichen Spiegel, auf der sicheren Seite auch für die Spannung vor dem
Aushub, aus der die Setzung ihre Wiederbelastung nimmt.

DIE VORGABEN (nach Vorgabe, nicht vom Benutzer):
Ein Quader 2.0 × 2.0 × 0.6 m unter einer Stütze 0.4 × 0.4 m, ⌀16 @ 150 in
beiden Richtungen, 0.4 m Auffüllung darüber; der Streifen 1.2 m breit und
0.5 m hoch unter einer Wand von 0.3 m, quer ⌀12 @ 150 und längs ⌀10 @ 200.
Die Sohle 1 m unter Terrain, eine Schicht von 10 m, das Grundwasser am
Terrain, wie beim Grundbruch und beim Pfahl. Die Beiwerte des Grundbruchs
wie dort, s_zul = 20 mm wie bei der Setzung, allgemeines Abscheren mit dem
Hinweis des Buchs, wie dort (Plan vom 2026-12-18). Eine Kombination der
Tragsicherheit mit N = 1000 kN, eine des Gebrauchs mit 700 kN -- am
Streifen 400 und 280 kN/m.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from types import SimpleNamespace
from typing import Any, Callable, ClassVar, Dict, List, NamedTuple, Optional, Tuple

from opencivil.core.einheiten import (
    GRAD, KN, KN_PRO_M, KN_PRO_M3, KNM, KNM_PRO_M, M, M2, MM, Groesse,
)
from opencivil.core.sprache import T, verbunden
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.fundament.bauteil import (
    BAUGRUND, VORGABEN_EINZEL, VORGABEN_STREIFEN, Einzelfundament, Kombinationsart,
    Lastkombination, Streifenfundament,
)
from opencivil.fundament.geometrie import Form, Plattenseiten, Seiten, Stuetzenform
from opencivil.geotechnik.fundament import VORGABEN as GRUNDBRUCHVORGABEN
from opencivil.geotechnik.fundamentform import Fundamentform
from opencivil.geotechnik.setzung import VORGABEN as SETZUNGSVORGABEN
from opencivil.geotechnik.tragfaehigkeit import Abscheren
from opencivil.geotechnik.verhalten import Verhalten
from opencivil.nachweis.rissanforderung import Rissanforderung
from opencivil.nachweis.ueberdeckung import Expositionsklasse, Untergrund
from opencivil.nachweis.verankerung import Endausbildung
from opencivil.projekt.boden import MitSchichten
from opencivil.projekt.eintraege import BauteilEintrag, Beschreibung
from opencivil.projekt.fallnamen import Fallnamen
from opencivil.projekt.felder import als_groesse, bereich
from opencivil.projekt.materialfelder import materialfeld
from opencivil.projekt.namen import erster_name, naechster_name
from opencivil.projekt.setzung import SchichtEintrag
from opencivil.querschnitt.platte import Richtung


# ===========================================================================
# Die Kombinationen
# ===========================================================================


@dataclass
class FundamentkombinationEintrag(Beschreibung):
    """
    Was oben auf ein Einzelfundament wirkt, an der Stütze: N als Druck, die
    Momente und die Querkräfte -- im Gebrauch oder als Bemessungswerte der
    Tragsicherheit (:class:`~opencivil.fundament.bauteil.Lastkombination`).
    """

    IM_ORT = T("Kombination")

    name: str
    art: Kombinationsart = Kombinationsart.TRAGSICHERHEIT
    N: float = bereich(1000.0, heisst=T("Normalkraft N"), einheit=KN, ab=0.0)
    M_x: float = bereich(0.0, heisst=T("Moment M_x"), einheit=KNM)
    """Hebt die Pressung am Rand +x, wie eine Last, die in +x neben der Achse steht."""

    M_y: float = bereich(0.0, heisst=T("Moment M_y"), einheit=KNM)
    V_x: float = bereich(0.0, heisst=T("Querkraft V_x"), einheit=KN)
    """Wirkt in +x; an der Sohle kommt V_x · h zum Moment."""

    V_y: float = bereich(0.0, heisst=T("Querkraft V_y"), einheit=KN)
    aktiv: bool = True
    """Ob die Kombination gerechnet wird. Ausgeschaltet bleibt sie stehen."""

    setzung: str = ""
    """Die Kennung ihrer Setzung -- im Gebrauch ein gebundener Eintrag (Dateikopf)."""

    def lastkombination(self) -> Lastkombination:
        """Die Kombination, wie der Kern sie liest -- in der Einheit jedes Feldes."""
        g = lambda feld: als_groesse(self, feld)  # noqa: E731 -- nur hier
        return Lastkombination(self.name, self.art, g("N"), g("M_x"), g("M_y"), g("V_x"),
                               g("V_y"))


@dataclass
class StreifenkombinationEintrag(Beschreibung):
    """Was oben auf ein Streifenfundament wirkt, an der Wand, je Meter: N, M und V."""

    IM_ORT = T("Kombination")

    name: str
    art: Kombinationsart = Kombinationsart.TRAGSICHERHEIT
    N: float = bereich(400.0, heisst=T("Normalkraft N"), einheit=KN_PRO_M, ab=0.0)
    M: float = bereich(0.0, heisst=T("Moment M"), einheit=KNM_PRO_M)
    """Um die Achse der Wand: hebt die Pressung am Rand +x."""

    V: float = bereich(0.0, heisst=T("Querkraft V"), einheit=KN_PRO_M)
    """Quer zur Wand, in +x; an der Sohle kommt V · h zum Moment."""

    aktiv: bool = True
    """Ob die Kombination gerechnet wird. Ausgeschaltet bleibt sie stehen."""

    setzung: str = ""
    """Die Kennung ihrer Setzung -- im Gebrauch ein gebundener Eintrag (Dateikopf)."""

    def lastkombination(self) -> Lastkombination:
        """Die Kombination, wie der Kern sie liest: je Meter, ohne y."""
        null_m, null_v = Groesse(0.0, KNM_PRO_M), Groesse(0.0, KN_PRO_M)
        return Lastkombination(self.name, self.art, als_groesse(self, "N"),
                               als_groesse(self, "M"), null_m, als_groesse(self, "V"), null_v)


# ===========================================================================
# Was die Maske zeigt, ausser den Vorgaben des Kerns
# ===========================================================================


def _feld(gruppen: Tuple[Gruppe, ...], kurz: str) -> Feld:
    """
    Ein Feld von Grundbruch oder Setzung, wie sie es selbst beschreiben -- mit
    Zeichen, Normstelle und Hinweis an einer Stelle. Gesucht unter jeder
    Stellung ihrer Wahlen: γ_cu gibt es nur undrainiert.
    """
    for verhalten in Verhalten:
        wahl = SimpleNamespace(verhalten=verhalten, form=Fundamentform.RECHTECK)
        for g in gruppen:
            for f in g.fuer(wahl):
                if f.kurz == kurz:
                    return f
    raise KeyError(kurz)


def beiwerte(verhalten: Verhalten) -> Tuple[str, ...]:
    """Die Beiwerte des Grundbruchs je Verhalten: drainiert mit der Sohlreibung."""
    if verhalten is Verhalten.DRAINIERT:
        return ("gamma_phi", "gamma_c", "delta_faktor", "gamma_R")
    return ("gamma_cu", "gamma_R")


#: Die Kacheln des Baugrunds, nach den Vorgaben des Kerns -- ausser seinem
#: M_E: das kommt aus dem Boden unter der Sohle. Die Tiefen der Sohle und
#: des Grundwassers wie beim Grundbruch; die Schichten stehen für sich. Die
#: Beiwerte des gebundenen Grundbruchs je Verhalten, wie er sie zeigt, und
#: s_zul der gebundenen Setzungen.
GEOTECHNIK = (
    Gruppe(T("Baugrund"), lambda: tuple(_feld(GRUNDBRUCHVORGABEN, n) for n in ("t", "t1"))),
    Gruppe(T("Grundbruch und Setzung"), lambda verhalten: (
        *(_feld(GRUNDBRUCHVORGABEN, n) for n in beiwerte(verhalten)),
        _feld(SETZUNGSVORGABEN, "s_zul")), nach=("verhalten",)),
)


def _ohne_baugrund(gruppen: Tuple[Gruppe, ...]) -> Tuple[Gruppe, ...]:
    """Die Vorgaben des Kerns ohne seinen Baugrund -- dessen M_E kommt aus dem Boden."""
    return tuple(g for g in gruppen if g is not BAUGRUND)


# ===========================================================================
# Das Fundament
# ===========================================================================


class Bindung(NamedTuple):
    """Ein Eintrag, den ein Fundament bindet, wie das Projekt ihn ohne Rechnung kennt."""

    liste: str
    """Die Liste seiner App: «grundbrueche», «setzungen»."""

    name: str
    """Wie er heisst -- der Aufbau gibt ihm denselben Namen."""



@dataclass
class Fundamenteintrag(MitSchichten, BauteilEintrag):
    """
    Was Einzel- und Streifenfundament gleich haben -- siehe Dateikopf. Die
    Namen der Zahlen sind die Kurznamen der Vorgaben des Kerns.
    """

    STREIFEN: ClassVar[bool] = False
    KERN: ClassVar[type]
    """Die Klasse des Kerns, :class:`~opencivil.fundament.bauteil.Einzelfundament` oder ein Streifen."""

    KOMBINATION: ClassVar[type]

    SCHICHT = SchichtEintrag

    kennung: str
    name: str

    beton: str = materialfeld("beton")
    stahl: str = materialfeld("betonstahl")

    form: Form = Form.QUADER
    seiten: Seiten = Seiten.GENEIGT
    """Wie die Seiten einer Vertiefung in der Bodenplatte stehen; der Trog ist immer geneigt."""

    B_x: float = bereich(2.0, heisst=T("Länge der Sohle B_x"), einheit=M, ueber=0.0)
    h: float = bereich(0.6, heisst=T("Höhe h"), einheit=M, ueber=0.0)
    h_R: float = bereich(0.3, heisst=T("Höhe am Rand h_R"), einheit=M, ueber=0.0)
    a_A: float = bereich(0.05, heisst=T("Absatz a_A"), einheit=M, ab=0.0)
    alpha: float = bereich(60.0, heisst=T("Neigung der Seiten α"), einheit=GRAD, ueber=0.0,
                           bis=90.0)
    h_P: float = bereich(0.3, heisst=T("Dicke der Bodenplatte h_P"), einheit=M, ueber=0.0)
    c_x: float = bereich(0.4, heisst=T("Breite der Stütze c_x"), einheit=M, ueber=0.0)

    gamma_A: float = bereich(20.0, heisst=T("Raumlast der Auflast γ_A"), einheit=KN_PRO_M3,
                             ab=0.0)
    h_A: float = bereich(0.4, heisst=T("Höhe der Auflast h_A"), einheit=M, ab=0.0)

    oben: bool = False
    """Ob es oben eine Bewehrung hat."""

    c_u: float = bereich(50.0, heisst=T("Überdeckung unten c_u"), einheit=MM, ab=0.0)
    c_R: float = bereich(50.0, heisst=T("Überdeckung seitlich c_R"), einheit=MM, ab=0.0)
    phi_x: float = bereich(16.0, heisst=T("Durchmesser ⌀_x"), einheit=MM, ueber=0.0)
    s_x: float = bereich(150.0, heisst=T("Teilung s_x"), einheit=MM, ueber=0.0)
    phi_y: float = bereich(16.0, heisst=T("Durchmesser ⌀_y"), einheit=MM, ueber=0.0)
    s_y: float = bereich(150.0, heisst=T("Teilung s_y"), einheit=MM, ueber=0.0)
    c_o: float = bereich(40.0, heisst=T("Überdeckung oben c_o"), einheit=MM, ab=0.0)
    phi_o: float = bereich(12.0, heisst=T("Durchmesser oben ⌀_o"), einheit=MM, ueber=0.0)
    s_o: float = bereich(200.0, heisst=T("Teilung oben s_o"), einheit=MM, ueber=0.0)
    phi_P: float = bereich(12.0, heisst=T("Durchmesser in der Bodenplatte ⌀_P"), einheit=MM,
                           ueber=0.0)
    endausbildung: Endausbildung = Endausbildung.AUFGEBOGEN
    """
    Wie die Stäbe am Rand enden: aufgebogen, wie im Kern (Benutzer,
    2026-12-19). Bei einem gedrungenen Fundament bleibt vom Beginn der
    Verankerung (SIA 262:2025, 5.5.3.7) bis zum Rand keine gerade Länge;
    bis 2026-12-19 kam ein neues Fundament mit geraden Stäben, und seine
    Verankerung stand auf 0.00.
    """

    untergrund: Untergrund = Untergrund.SAUBERKEITSSCHICHT
    expositionsklasse: Expositionsklasse = Expositionsklasse.XC2
    rissanforderung: Rissanforderung = Rissanforderung.NORMAL

    gamma_G_sup: float = bereich(1.35, heisst=T("Lastbeiwert γ_G,sup"), ueber=0.0)
    gamma_G_inf: float = bereich(1.0, heisst=T("Lastbeiwert γ_G,inf"), ueber=0.0)
    gamma_G_kipp: float = bereich(0.9, heisst=T("Lastbeiwert γ_G,inf für das Kippen"), ueber=0.0)
    D_max: float = bereich(32.0, heisst=T("Grösstkorn D_max"), einheit=MM, ueber=0.0)

    t: float = bereich(1.0, heisst=T("Tiefe t"), einheit=M, ueber=0.0)
    """Tiefe der Sohle unter Terrain, in m."""

    t1: float = bereich(0.0, heisst=T("Tiefe t_1"), einheit=M, ab=0.0)
    """Tiefe des höchsten möglichen Grundwasserspiegels unter Terrain, in m."""

    wasser: str = materialfeld("fluessigkeit")
    """Die Kennung des Grundwassers, einer Flüssigkeit."""

    verhalten: Verhalten = Verhalten.DRAINIERT
    abscheren: Abscheren = Abscheren.ALLGEMEIN
    gamma_phi: float = bereich(1.2, heisst=T("Partialfaktor γ_φ"), ueber=0.0)
    gamma_c: float = bereich(1.5, heisst=T("Partialfaktor γ_c"), ueber=0.0)
    gamma_cu: float = bereich(1.5, heisst=T("Partialfaktor γ_cu"), ueber=0.0)
    delta_faktor: float = bereich(1.0, heisst="δ_k/φ'_k", ueber=0.0)
    gamma_R: float = bereich(1.2, heisst=T("Widerstandsbeiwert γ_R"), ab=1.0)
    s_zul: float = bereich(20.0, heisst=T("Zulässige Setzung s_zul"), einheit=MM, ueber=0.0)

    beschreibung: str = ""
    """Freier Text -- geht in keine Rechnung ein."""

    grundbruch: str = ""
    """Die Kennung seines Grundbruchs, eines gebundenen Eintrags (Dateikopf)."""

    schichten: List[SchichtEintrag] = field(default_factory=list)
    """Die Schichten des Baugrunds, vom Terrain an nach unten."""

    # -- Fuer den Kern --------------------------------------------------------

    @classmethod
    def kerngruppen(cls) -> Tuple[Gruppe, ...]:
        """Die Vorgaben des Kerns, wie er sie in seiner Herleitung zeigt."""
        return VORGABEN_STREIFEN if cls.STREIFEN else VORGABEN_EINZEL

    def kernvorgaben(self) -> Dict[str, Groesse]:
        """
        Je Feld der Vorgaben des Kerns, das bei den Wahlen gilt, seine Zahl
        in der Einheit des Feldes (:func:`~opencivil.projekt.felder.als_groesse`)
        -- ohne M_E: das liest der Aufbau aus dem Boden unter der Sohle.
        """
        return {f.kurz: als_groesse(self, f.kurz) for g in _ohne_baugrund(self.kerngruppen())
                for f in g.fuer(self)}

    def lastkombinationen(self) -> List[Lastkombination]:
        """Die eingeschalteten Kombinationen, wie der Kern sie liest."""
        return [k.lastkombination() for k in self.kombinationen if k.aktiv]

    def wahlen(self) -> Dict[str, Any]:
        """Die Wahlen, wie der Kern sie nimmt (:class:`~opencivil.fundament.bauteil.Betonfundament`)."""
        return {"form": self.form, "seiten": self.seiten, "oben": self.oben,
                "untergrund": self.untergrund, "expositionsklasse": self.expositionsklasse,
                "endausbildung": self.endausbildung, "rissanforderung": self.rissanforderung}

    # -- Fuer die Oberflaeche -------------------------------------------------

    def kombination_anlegen(self, sprache: str = "de") -> Beschreibung:
        """
        «+ Kombination»: «Kombination 3» in ``sprache``, der Tragsicherheit,
        mit der Vorgabe ihrer Klasse. Die Kennung ihrer Setzung vergibt das
        Projekt (:meth:`gebundene_vergeben`).
        """
        name = naechster_name(T("Kombination"), (k.name for k in self.kombinationen),
                              sprache=sprache)
        kombination = self.KOMBINATION(name=name)
        self.kombinationen.append(kombination)
        return kombination

    # -- Fuer wer in Python baut (:mod:`opencivil.projekt.baukasten`) ------------

    def schicht(self, name: str, *, d: float, boden: str) -> SchichtEintrag:
        """Eine Schicht unten anfügen -- Dicke in m, der Boden als Kennung eines Materials."""
        eintrag = SchichtEintrag(name=name, d=d, boden=boden)
        self.schichten.append(eintrag)
        return eintrag

    def kombination(self, name: str, art: Kombinationsart = Kombinationsart.TRAGSICHERHEIT,
                    **lasten: float) -> Beschreibung:
        """
        Eine Kombination anfügen, ``art`` Tragsicherheit oder Gebrauch, die
        Lasten am Kopf als Stichwort -- in kN und kNm, am Streifen je Meter:
        ``N``, ``M_x``, ``V_x`` ... Die Kennung ihrer Setzung vergibt das
        Rechnen (:meth:`~opencivil.projekt.projekt.Projekt.aufbauen`).
        """
        kombination = self.KOMBINATION(name=name, art=art, **lasten)
        self.kombinationen.append(kombination)
        return kombination

    def fallnamen(self) -> List[Fallnamen]:
        """Die Namen der Kombinationen muessen sich unterscheiden."""
        return [Fallnamen.aus("kombinationen", T("Kombination"), self.kombinationen)]

    # -- Die gebundenen Eintraege ---------------------------------------------

    def gebunden(self) -> Dict[str, Bindung]:
        """
        Die Eintraege, die es bindet, je Kennung -- die es schon vergeben hat:
        der Grundbruch und die Setzungen seiner :meth:`setzungskombinationen`.
        Gebaut werden sie erst im Aufbau, genau diese.
        """
        heraus = {self.grundbruch: Bindung("grundbrueche", self.name)} if self.grundbruch else {}
        heraus.update({k.setzung: Bindung("setzungen", self.setzungsname(k))
                       for k in self.setzungskombinationen()})
        return heraus

    def setzungskombinationen(self) -> List[Beschreibung]:
        """
        Die Kombinationen mit einer Setzung: eingeschaltet, des Gebrauchs und
        schon mit ihrer Kennung. Eine andere traegt ihre Kennung auch
        (Dateikopf), aber eine Setzung gibt es zu ihr nicht -- bis 2026-12-18
        nannte :meth:`gebunden` auch sie, und der Zugang fuer Claude zeigte
        Setzungen, die keine Rechnung baute.
        """
        return [k for k in self.kombinationen
                if k.aktiv and k.setzung and k.art is Kombinationsart.GEBRAUCH]

    def setzungsname(self, kombination: Beschreibung) -> str:
        """Wie die Setzung einer Kombination heisst: «F1 – Kombination 2»."""
        return verbunden((self.name, kombination.name), " – ")

    def gebundene_vergeben(self, vergeben: Callable[[str], str], *, neu: bool = False,
                           vorher: Optional["Fundamenteintrag"] = None) -> None:
        """
        Jedem gebundenen Eintrag, dem sie fehlt, eine Kennung -- ``vergeben``
        gibt eine neue für die Liste seiner App (das Projekt kennt deren
        Vorsilbe). Mit ``neu`` jedem, auch wo sie schon steht: die Kopie
        eines Fundaments hat eigene. ``vorher`` ist die Sandbox, die dieses
        ersetzt: ihre Kennungen gehen an dieselben Stellen über, damit das
        Zuruecksetzen -- bei jedem Laden der Seite -- keine neuen verbraucht.
        """
        if neu:
            self.grundbruch = ""
            for k in self.kombinationen:
                k.setzung = ""
        if vorher is not None:
            self.grundbruch = self.grundbruch or vorher.grundbruch
            for k, alt in zip(self.kombinationen, vorher.kombinationen):
                k.setzung = k.setzung or alt.setzung
        if not self.grundbruch:
            self.grundbruch = vergeben("grundbrueche")
        for k in self.kombinationen:
            if not k.setzung:
                k.setzung = vergeben("setzungen")


@dataclass
class EinzelfundamentEintrag(Fundamenteintrag):
    """Ein Einzelfundament unter einer Stütze -- siehe Dateikopf."""

    BEZEICHNUNG = T("Einzelfundament")
    STAMM = T("Einzelfundament")
    VORGABEN = (*_ohne_baugrund(VORGABEN_EINZEL), *GEOTECHNIK)
    STREIFEN = False
    KERN = Einzelfundament
    KOMBINATION = FundamentkombinationEintrag

    def wahlen(self) -> Dict[str, Any]:
        return {**super().wahlen(), "stuetzenform": self.stuetzenform, "zuunterst": self.zuunterst}

    def gehoert(self) -> str:
        """Was ein gebundener Eintrag sagt, den jemand ändern will: wo es geht."""
        return T("gehört zum Einzelfundament «{name}» – dort ändern", name=self.name)

    def marke(self) -> str:
        """Woher ein gebundener Eintrag kommt, kurz -- an ihm in der Liste der Seite."""
        return T("aus Einzelfundament «{name}»", name=self.name)

    def herkunft(self) -> str:
        """Der erste Satz der Herleitung eines gebundenen Eintrags: woher er kommt."""
        return T("Gehört zum Einzelfundament «{name}»: entsteht bei jeder Rechnung neu aus ihm "
                 "und lässt sich nur dort ändern.", name=self.name)

    B_y: float = bereich(2.0, heisst=T("Länge der Sohle B_y"), einheit=M, ueber=0.0)
    stuetzenform: Stuetzenform = Stuetzenform.RECHTECK
    c_y: float = bereich(0.4, heisst=T("Breite der Stütze c_y"), einheit=M, ueber=0.0)
    D: float = bereich(0.4, heisst=T("Durchmesser der Stütze D"), einheit=M, ueber=0.0)
    zuunterst: Richtung = Richtung.X
    """Welche Lage der unteren Bewehrung zuunterst liegt."""

    A_E: float = bereich(25.0, heisst=T("Einzugsfläche A_E"), einheit=M2, ueber=0.0)
    kombinationen: List[FundamentkombinationEintrag] = field(default_factory=list)

    @classmethod
    def neu(cls, kennung: str = "", name: str = "", *,
            sprache: str = "de") -> "EinzelfundamentEintrag":
        """Ein frisches Einzelfundament, wie die Oberflaeche es anlegt -- siehe Dateikopf."""
        return cls(kennung=kennung, name=name, schichten=[_erste_schicht(sprache)],
                   kombinationen=_erste_kombinationen(cls.KOMBINATION, sprache, 1000.0, 700.0))


@dataclass
class StreifenfundamentEintrag(Fundamenteintrag):
    """Ein Streifenfundament unter einer Wand, je Meter -- siehe Dateikopf."""

    BEZEICHNUNG = T("Streifenfundament")
    STAMM = T("Streifenfundament")
    VORGABEN = (*_ohne_baugrund(VORGABEN_STREIFEN), *GEOTECHNIK)
    STREIFEN = True
    KERN = Streifenfundament
    KOMBINATION = StreifenkombinationEintrag

    def wahlen(self) -> Dict[str, Any]:
        return {**super().wahlen(), "plattenseiten": self.plattenseiten}

    def gehoert(self) -> str:
        """Was ein gebundener Eintrag sagt, den jemand ändern will: wo es geht."""
        return T("gehört zum Streifenfundament «{name}» – dort ändern", name=self.name)

    def marke(self) -> str:
        """Woher ein gebundener Eintrag kommt, kurz -- an ihm in der Liste der Seite."""
        return T("aus Streifenfundament «{name}»", name=self.name)

    def herkunft(self) -> str:
        """Der erste Satz der Herleitung eines gebundenen Eintrags: woher er kommt."""
        return T("Gehört zum Streifenfundament «{name}»: entsteht bei jeder Rechnung neu aus ihm "
                 "und lässt sich nur dort ändern.", name=self.name)

    plattenseiten: Plattenseiten = Plattenseiten.BEIDE
    """In einer Bodenplatte: auf beiden Seiten oder nur auf einer, +x -- die Aussenwand."""

    b_E: float = bereich(5.0, heisst=T("Einzugsbreite b_E"), einheit=M, ueber=0.0)
    kombinationen: List[StreifenkombinationEintrag] = field(default_factory=list)

    @classmethod
    def neu(cls, kennung: str = "", name: str = "", *,
            sprache: str = "de") -> "StreifenfundamentEintrag":
        """Ein frischer Streifen, wie die Oberflaeche ihn anlegt -- siehe Dateikopf."""
        return cls(kennung=kennung, name=name, B_x=1.2, h=0.5, c_x=0.3, h_A=0.5,
                   phi_x=12.0, phi_y=10.0, s_y=200.0, schichten=[_erste_schicht(sprache)],
                   kombinationen=_erste_kombinationen(cls.KOMBINATION, sprache, 400.0, 280.0))


def _erste_schicht(sprache: str) -> SchichtEintrag:
    """Die Schicht eines frischen Fundaments: 10 m, der Boden kommt mit den ersten Materialien."""
    return SchichtEintrag(name=erster_name(T("Schicht"), sprache), d=10.0)


def _erste_kombinationen(klasse: type, sprache: str, N_ts: float, N_gz: float) -> list:
    """Eine Kombination der Tragsicherheit und eine des Gebrauchs."""
    erste = erster_name(T("Kombination"), sprache)
    zweite = naechster_name(T("Kombination"), (erste,), sprache=sprache)
    return [klasse(name=erste, art=Kombinationsart.TRAGSICHERHEIT, N=N_ts),
            klasse(name=zweite, art=Kombinationsart.GEBRAUCH, N=N_gz)]


#: Die beiden Klassen, für wen fragt, ob ein Eintrag ein Fundament ist.
FUNDAMENTE = (EinzelfundamentEintrag, StreifenfundamentEintrag)
