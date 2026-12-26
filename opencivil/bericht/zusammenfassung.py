"""
opencivil/bericht/zusammenfassung.py -- was in der Zusammenfassung steht.

VERANTWORTUNG:
Je Bauteil seine Karten, in ihrer Folge (:func:`karten`): was ueber der
Nachweistabelle steht (Angaben, Bewehrung, die Faktoren des Grundbruchs oder
die Schichten der Setzung), die gefuehrten Urteile mit dem, was darunter
steht (Hinweise, still verfehlte), und was auch ohne Lastfall dasteht
(Kennzahlen, Schubfluss, Produkte). Als Bloecke und Saetze, nicht als
Aussehen: dieselben Karten setzen der Bericht
(:func:`opencivil.bericht.gliederung.bericht`), die Oberflaeche
(:func:`opencivil.web.loesungsdaten.zusammenfassungen`), der Zugang fuer Claude
(:func:`opencivil.mcp.ausgabe.rechnung`) und die Konsole
(:func:`opencivil.bericht.konsole.zusammenfassung`), jede auf ihre Art.

WARUM EIN EIGENES MODUL:
Vorher baute jede Darstellung ihre Zeilen selbst, und sie liefen schon
auseinander, bevor jemand es merkte: die Oberflaeche nannte einen still
verfehlten Nachweis mit seinem ausgeschriebenen Namen, die Konsole mit dem
langen Urteilsnamen; die eine liess leere Platten weg, die andere nicht; der
Bericht fasste die Nachweise flach zusammen, ohne Platten, sodass zwei
Kombinationen «Feld» zweier Platten nicht zu unterscheiden waren. Welche
Urteile zu einer Platte gehoeren, wie ein Nachweis in der Spalte heisst und
was unter der Tabelle steht, steht jetzt hier und nur hier.

Bis 2026-12-11 legte trotzdem jede Darstellung ihre Karten selbst: der
Bericht sagte «Kein Nachweis geführt.», die Seite «Kein Nachweis: …» mit dem
Grund; der Zugang fuer Claude liess Kennzahlen, Schubfluss und Produkte weg,
und die Konsole zeigte nur die Tabelle der Nachweise. Eine neue Karte stand
im Bericht von selbst, auf der Seite erst mit eigenem Code, im Zugang nie.
"""

from __future__ import annotations

import dataclasses
import math
from dataclasses import dataclass
from enum import Enum
from typing import TYPE_CHECKING, Any, Callable, Dict, List, Optional, Sequence, Tuple, Union

from opencivil.core.nachweis import NachweisUrteil, Stand, gesamturteil
from opencivil.core.einheiten import MM, MM2, Groesse, fest
from opencivil.core.latex import Mathe, Zelle, als_text, formeltext
from opencivil.core.protokoll import (
    Block, GleichungBlock, HinweisArt, HinweisBlock, TabellenBlock, TextBlock,
)
from opencivil.core.rechenwerk import Loesung
from opencivil.core.sprache import T, verbunden
from opencivil.core.wert import Kennzahl, Wert, WertDef
from opencivil.boeschung import herleitung as boeschung
from opencivil.durchstanzen import kennwerte as durchstanzen
from opencivil.erdbeben import ersatzkraft
from opencivil.fundament import uebersicht as fundamentuebersicht
from opencivil.geotechnik import fundament, grundbruch, setzung
from opencivil.mauerwerk import uebersicht as mauerwerkuebersicht
from opencivil.pfahl import uebersicht as pfahluebersicht
from opencivil.stuetzmauer import uebersicht as stuetzmaueruebersicht
from opencivil.verbindungen import uebersicht as verbindungsuebersicht
from opencivil.querschnitt.platte import BREITE_Y_MM, Plattenquerschnitt
from opencivil.stabwerk.system import Meldung

if TYPE_CHECKING:
    from opencivil.projekt import Aufbau


@dataclass(frozen=True)
class Zeile:
    """Ein Urteil, wie es in der Zusammenfassung steht."""

    nachweis: str
    """
    Die Nachweisart ausgeschrieben. Jedes Urteil hat sie: :meth:`Nachweis.rechne`
    stempelt sie auf, aus ``LANGNAME`` oder dem Thema des Nachweises.
    """

    fall: str
    """Der Fall oder die Lage; leer, wo es keinen gibt."""

    widerstand: Optional[Wert]
    einwirkung: Optional[Wert]
    urteil: NachweisUrteil
    """Fuer alles Weitere: erfuellt, Grad, Begruendung, Hinweis."""

    @classmethod
    def aus(cls, urteil: NachweisUrteil) -> "Zeile":
        return cls(nachweis=urteil.langname,
                   fall=urteil.fall, widerstand=urteil.widerstand,
                   einwirkung=urteil.einwirkung, urteil=urteil)

    @property
    def bezeichnung(self) -> str:
        """Nachweis und Fall in einem -- fuer einen Satz, wo keine Spalten sind."""
        return verbunden([teil for teil in (self.nachweis, self.fall) if teil], " – ")


class Satzart(str, Enum):
    """Was ein Satz unter einer Karte ist -- danach setzt ihn jede Darstellung auf ihre Art."""

    HINWEIS = "hinweis"
    """
    Was eine Pruefung ausdruecklich meldet, nach Grund gebuendelt
    (:func:`hinweise`); warum ein Schnitt keinen Schubfluss hat; was zu einer
    Stueckliste zu sagen ist.
    """

    WARNUNG = "warnung"
    """Rot: eine Regel des Herstellers ist verletzt."""

    VERFEHLT = "verfehlt"
    """
    Ein nicht erfuellter Nachweis mit seiner Begruendung -- fuer Bericht,
    Konsole und Zugang, die keine Zeile rot hinterlegen und keine Begruendung
    beim Darueberfahren zeigen. Die Seite laesst ihn weg.
    """

    STILL = "still"
    """Ein ausgeschalteter Nachweis, der nicht aufgeht (:func:`stiller_hinweis`)."""

    LEER = "leer"
    """Kein Nachweis -- und warum, wo es einen Grund gibt (:func:`leersatz`)."""


@dataclass(frozen=True)
class Kartensatz:
    """Ein Satz unter einer Karte."""

    text: str
    art: Satzart = Satzart.HINWEIS

    def block(self) -> Block:
        """Im Bericht: ohne Nachweis ein Text, sonst ein Hinweis -- rot, wo etwas verfehlt ist."""
        if self.art is Satzart.LEER:
            return TextBlock(text=self.text)
        rot = self.art in (Satzart.WARNUNG, Satzart.VERFEHLT)
        return HinweisBlock(text=self.text, art=HinweisArt.WARNUNG if rot else HinweisArt.INFO)


@dataclass(frozen=True)
class Auge:
    """
    Das Auge einer Tabellenzeile auf der Seite: wohin es in der Herleitung
    zeigt, wie das Ziel dort heisst und was die Zeile beim Darueberfahren
    sagt -- die Begruendung eines Urteils, die Erklaerung einer Kennzahl. Ein
    Urteil traegt seinen Stand: danach faerbt die Seite die Zeile.
    """

    ziel: str
    bezeichnung: str
    erklaerung: str = ""
    stand: Optional[Stand] = None


@dataclass(frozen=True)
class Karte:
    """
    Ein Teil der Zusammenfassung eines Bauteils: die Angaben, eine Uebersicht
    (die Bewehrung einer Platte, die Faktoren eines Grundbruchs …), die
    Nachweise, die Kennzahlen, der Schubfluss, die Produkte. Welche Karten
    ein Bauteil hat und in welcher Folge, sagt :func:`karten`.
    """

    art: str
    """
    Woran man sie erkennt: ``angaben``, ``uebersicht``, ``nachweise``,
    ``kennzahlen``, ``schubfluss`` oder ``produkte``.
    """

    titel: str
    """Ihr Kopf auf der Seite und auf der Konsole."""

    bloecke: Tuple[Union[GleichungBlock, TabellenBlock], ...] = ()
    """Eine Gleichung oder eine Tabelle -- im Bericht mit ihrem eigenen Titel."""

    augen: Tuple[Auge, ...] = ()
    """Je Zeile ihrer Tabelle das Auge -- leer, wo die Zeilen keines haben."""

    saetze: Tuple[Kartensatz, ...] = ()
    """Was darunter steht."""

    grad_spalte: Optional[int] = None
    """Welche Spalte ihrer Tabelle den Erfuellungsgrad traegt (:data:`GRAD_SPALTE`)."""

    stapel: Tuple[int, ...] = ()
    """Welche zwei Spalten die Seite uebereinander setzt (:data:`STAPEL_SPALTEN`)."""

    @property
    def leer(self) -> bool:
        """Ob sie nur sagt, dass es keinen Nachweis gibt."""
        return not self.bloecke and all(s.art is Satzart.LEER for s in self.saetze)


@dataclass(frozen=True)
class Bauteil:
    """Die Zusammenfassung eines Bauteils -- einer Platte oder einer Analyse."""

    kennung: str
    name: str
    """Leer fuer die eine Gruppe eines Rechenwerks ohne Bauteile."""

    zeilen: List[Zeile]
    """Die gefuehrten Urteile -- je Nachweis mit Lagen nur die schlechtere."""

    stille: List[Zeile]
    """Was ausgeschaltet ist und trotzdem nicht aufgeht."""

    art: str = "platte"
    """``platte`` oder ``querschnittsanalyse`` -- was ueber der Tabelle steht,
    haengt daran."""

    karten: Tuple[Karte, ...] = ()
    """Was von ihm in der Zusammenfassung steht, in dieser Folge (:func:`karten`)."""

    @property
    def leer(self) -> bool:
        return not self.zeilen and not self.stille


@dataclass(frozen=True)
class Zusammenfassung:
    """Alle Bauteile, das Gesamturteil und was beim Aufbau auffiel."""

    bauteile: List[Bauteil]
    satz: str
    """
    Das Gesamturteil als Satz (:func:`~opencivil.core.nachweis.gesamturteil`):
    Bericht und Konsole sagen dasselbe, auch wenn sich ein Nachweis nicht
    fuehren liess.
    """

    gefuehrt: bool
    """Ob ueberhaupt einer gefuehrt wurde -- sonst gibt es kein Gesamturteil."""

    warnungen: List[str]


def zusammenfassen(aufbau: Optional["Aufbau"], loesung: Loesung) -> Zusammenfassung:
    """
    Die Zeilen und Karten je Bauteil, in der Reihenfolge der Beschreibung:
    erst die Platten, dann die Querschnittsanalysen. Eine Gruppe hat jedes
    Bauteil, das Nachweise fuehren kann oder etwas anderes zusammenzufassen
    hat, Kennzahlen oder den Schubfluss -- auch ohne Lastfall, wie auf dem
    Bildschirm; ohne Nachweis sagt es das (:func:`leersatz`) und zeigt den
    Rest. Ein Balkensystem hat nichts davon und darum keine Gruppe -- seine
    Ergebnisse stehen in seiner Herleitung.

    Die Urteile kommen fertig aus der Loesung: ohne die stillen, und je
    Nachweis, der seine Lagen sammelt, nur die schlechteste. Hier zu filtern
    hiesse, diese Regel ein zweites Mal zu schreiben.

    Ohne Aufbau -- ein Rechenwerk, das keine Bauteile kennt -- stehen alle
    Urteile in einer Gruppe ohne Namen. Ein Weg fuer beide Faelle, nicht zwei.
    """
    if aufbau is None:
        bauteile = [Bauteil(
            kennung="", name="",
            zeilen=[Zeile.aus(u) for u in loesung.gefuehrte_urteile],
            stille=[Zeile.aus(u) for u in loesung.stille_maengel],
        )]
    else:
        bauteile = [
            Bauteil(
                kennung=b.kennung,
                name=b.name,
                zeilen=[Zeile.aus(u) for u in
                        aufbau.urteile_von(b.kennung, loesung.gefuehrte_urteile)],
                stille=[Zeile.aus(u) for u in
                        aufbau.urteile_von(b.kennung, loesung.stille_maengel)],
                art=b.art.name,
            )
            for b in aufbau.bauteile()
            if b.art.felder or b.kennzahlen or b.schubfluss is not None
        ]
    bauteile = [dataclasses.replace(b, karten=karten(aufbau, b, loesung)) for b in bauteile]
    return Zusammenfassung(
        bauteile=bauteile,
        satz=gesamturteil(loesung.gefuehrte_urteile),
        gefuehrt=bool(loesung.gefuehrte_urteile),
        warnungen=[w.text for w in aufbau.warnungen] if aufbau is not None else [],
    )


# ===========================================================================
# Die Karten
# ===========================================================================


def karten(aufbau: Optional["Aufbau"], bauteil: Bauteil, loesung: Loesung) -> Tuple[Karte, ...]:
    """
    Die Karten eines Bauteils, in ihrer Folge: was es ist (:func:`angaben`)
    -- nur mit einem Urteil: ohne steht keine Rechnung dahinter --, seine
    Nachweise, zuletzt, was auch ohne Lastfall dasteht: Kennzahlen,
    Schubfluss, Produkte. Ohne Aufbau nur die Nachweise. Eine Art, die keine
    Nachweise führt -- der Erddruck mit seinen Bemessungswerten als
    Kennzahlen --, hat keine Karte der Nachweise: «Kein Nachweis geführt.»
    stünde dort immer.
    """
    if aufbau is None:
        return (_nachweiskarte(bauteil, ""),)
    oben: List[Karte] = []
    if not bauteil.leer:
        gleichung, tabelle = angaben(aufbau, bauteil.kennung, loesung)
        if gleichung.latex:
            oben.append(Karte("angaben", gleichung.titel, (gleichung,)))
        if tabelle is not None:
            oben.append(Karte("uebersicht", tabelle.titel, (tabelle,)))
    teil = aufbau.bauteil(bauteil.kennung)
    nachweise = ((_nachweiskarte(bauteil, teil.ohne_nachweis, teil.hinweise),)
                 if teil.art.felder else ())
    return (*oben, *nachweise, *_darunter(aufbau, bauteil.kennung, loesung))


def leersatz(grund: str) -> str:
    """
    Was an der Stelle der Nachweise steht, wo es keinen gibt -- mit dem Grund,
    wo einer fehlt (:meth:`~opencivil.projekt.aufbau.kern.Aufbau.ohne_nachweis`).
    Bis 2026-12-11 sagte der Bericht «Kein Nachweis geführt.», die Seite «Kein
    Nachweis gerechnet.» oder den Grund.
    """
    return T("Kein Nachweis: {grund}.", grund=grund) if grund else T("Kein Nachweis geführt.")


def _nachweiskarte(bauteil: Bauteil, grund: str, weitere: Sequence[str] = ()) -> Karte:
    """
    Die Nachweise: die Tabelle der gefuehrten, je Zeile mit ihrem Auge, und
    darunter, nach Grund gebuendelt, was eine Pruefung ausdruecklich meldet
    (:func:`hinweise`), die ``weiteren`` Hinweise des Bauteils, die kein
    Nachweis sagt, jeder nicht erfuellte, den kein solcher Hinweis schon
    erklaert, und die still verfehlten. Ist keiner gefuehrt, sagt es statt
    der Tabelle der Leersatz -- auch, wo ausgeschaltete nicht aufgehen: bis
    2026-12-11 sagte das nur die Konsole, die Seite zeigte eine leere Tabelle.
    """
    saetze = [] if bauteil.zeilen else [Kartensatz(leersatz(grund), Satzart.LEER)]
    saetze += [Kartensatz(text) for text in [*hinweise(bauteil), *weitere]]
    saetze += [Kartensatz(T("{nachweis}: nicht erfüllt. {begruendung}", nachweis=z.bezeichnung,
                            begruendung=z.urteil.begruendung) if z.urteil.begruendung
                          else T("{nachweis}: nicht erfüllt.", nachweis=z.bezeichnung),
                          Satzart.VERFEHLT)
               for z in bauteil.zeilen
               if z.urteil.stand is Stand.VERFEHLT and not z.urteil.hinweis]
    saetze += [Kartensatz(stiller_hinweis(z), Satzart.STILL) for z in bauteil.stille]
    return Karte(
        "nachweise", T("Nachweise"),
        bloecke=(nachweistabelle(bauteil),) if bauteil.zeilen else (),
        augen=tuple(Auge(z.urteil.ziel, z.bezeichnung, z.urteil.begruendung, z.urteil.stand)
                    for z in bauteil.zeilen),
        saetze=tuple(saetze), grad_spalte=GRAD_SPALTE, stapel=STAPEL_SPALTEN)


def _darunter(aufbau: "Aufbau", kennung: str, loesung: Loesung) -> List[Karte]:
    """
    Was unter den Nachweisen eines Bauteils steht, auch ohne Lastfall: die
    Kennzahlen, der Schubfluss mit seinen Saetzen und die Produkte mit ihren
    -- als Warnung, was eine Regel des Herstellers verletzt. Was ein Bauteil
    nicht hat, fehlt.
    """
    heraus: List[Karte] = []
    zahlen = kennzahlen(aufbau, kennung, loesung)
    if zahlen:
        heraus.append(Karte("kennzahlen", T("Kennzahlen"), (kennzahlentabelle(zahlen),),
                            augen=tuple(Auge(w.id, k.beschriftung, k.erklaerung)
                                        for k, w in zahlen)))
    fluss, saetze = schubfluss(aufbau, kennung, loesung)
    if fluss is not None or saetze:
        zeilen = aufbau.bauteil(kennung).schubfluss.zeilen if fluss is not None else ()
        heraus.append(Karte("schubfluss", T("Schubfluss"), (fluss,) if fluss is not None else (),
                            augen=tuple(Auge(z.v.id, verbunden((z.schnitt, z.fall), ", "))
                                        for z in zeilen),
                            saetze=tuple(Kartensatz(s) for s in saetze)))
    stueckliste, meldungen = produkte(aufbau, kennung, loesung)
    if stueckliste is not None or meldungen:
        heraus.append(Karte(
            "produkte", T("Produkte"), (stueckliste,) if stueckliste is not None else (),
            saetze=tuple(Kartensatz(m.text, Satzart.WARNUNG if m.fehler else Satzart.HINWEIS)
                         for m in meldungen)))
    return heraus


# ===========================================================================
# Die Nachweistabelle
# ===========================================================================

#: Eine Spalte *Urteil* gibt es nicht: sie stand neben dem Erfuellungsgrad
#: und sagte dasselbe noch einmal. *Nachweis* und *Bezeichnung* stehen
#: dagegen getrennt -- vorher stand dort ``M-N: Feld``, und zwei Kombinationen
#: gleichen Namens in x und y ergaben zweimal dieselbe Zeile.
NACHWEISKOPF: List[Zelle] = [
    T("Nachweis"), T("Bezeichnung"), T("Widerstand"), T("Einwirkung"), Mathe(r"\alpha_{eff}"),
]

#: Welche Spalte den Erfuellungsgrad traegt. Die Oberflaeche hinterlegt genau
#: sie -- zaehlen statt raten, sonst haenge die Einfaerbung an der Reihenfolge
#: der Kopfzeile.
GRAD_SPALTE = 4

#: Widerstand und Einwirkung: die Oberflaeche setzt sie uebereinander in eine
#: Zelle, der Bericht behaelt beide Spalten.
STAPEL_SPALTEN = (2, 3)

#: Nachweis und Bezeichnung duerfen umbrechen: mit zwei Formeln daneben
#: liefe die Tabelle im Bericht sonst ueber den Rand.
AUSRICHTUNG = "LLrrr"


def _groesse(wert: Optional[Wert]) -> Zelle:
    """Feste Stellenzahl -- in einer Spalte steht immer dieselbe Groesse."""
    if wert is None:
        return "–"
    zahl = wert.groesse.in_einheit(wert.einheit)
    return Mathe(rf"{wert.symbol} = {fest(zahl, wert.definition.stellen)}"
                 rf"{wert.einheit.als_latex()}")


def _grad(urteil: NachweisUrteil) -> Zelle:
    """
    Der Erfuellungsgrad -- liess sich der Nachweis nicht fuehren oder gab es
    nichts nachzuweisen, ein Strich wie in _groesse.
    """
    return urteil.gradtext() if urteil.stand.strich else Mathe(urteil.gradtext(latex=True))


def nachweistabelle(bauteil: Bauteil) -> TabellenBlock:
    """Je gefuehrtes Urteil eine Zeile, in der Folge von :attr:`Bauteil.zeilen`."""
    return TabellenBlock(
        kopf=NACHWEISKOPF,
        zeilen=[[z.nachweis, z.fall or "–", _groesse(z.widerstand),
                 _groesse(z.einwirkung), _grad(z.urteil)]
                for z in bauteil.zeilen],
        ausrichtung=AUSRICHTUNG,
    )


def hinweise(bauteil: Bauteil) -> List[str]:
    """
    Was unter der Tabelle stehen muss, nach Grund gebuendelt.

    Nur was eine Pruefung ausdruecklich meldet (siehe
    :attr:`NachweisUrteil.hinweis`): ein Widerstand von null erklaert sich
    nicht von selbst. Eine ganze Tragrichtung ohne Bewehrung laesst aber jeden
    ihrer Nachweise aus demselben Grund ausfallen -- sechsmal derselbe Satz
    waere keine Erklaerung, sondern eine Wand.
    """
    nach_grund: Dict[str, List[str]] = {}
    for zeile in bauteil.zeilen:
        if zeile.urteil.hinweis:
            nach_grund.setdefault(zeile.urteil.hinweis, []).append(zeile.bezeichnung)
    return [T("{wo}: {grund}", wo=verbunden(namen, ", "), grund=grund)
            for grund, namen in nach_grund.items()]


def stiller_hinweis(zeile: Zeile) -> str:
    """
    Ein ausgeschalteter Nachweis, der nicht aufgeht -- als Satz.

    Er steht weder in der Tabelle noch in der Herleitung. Die Begruendung ist
    darum das Einzige, was sagt, woran es fehlt.
    """
    grad = zeile.urteil.gradtext()
    satz = (T("{name}: nicht erfüllt (α_eff = {grad}), ausgeschaltet.", name=zeile.bezeichnung,
              grad=grad) if grad else
            T("{name}: nicht erfüllt, ausgeschaltet.", name=zeile.bezeichnung))
    begruendung = zeile.urteil.begruendung
    return verbunden([satz, begruendung], " ") if begruendung else satz


# ===========================================================================
# Ueber der Tabelle
# ===========================================================================


Angaben = Tuple[GleichungBlock, Optional[TabellenBlock]]


def angaben(aufbau: "Aufbau", kennung: str, loesung: Loesung) -> Angaben:
    """
    Was ueber der Nachweistabelle eines Bauteils steht: eine Zeile mit den
    Angaben und eine Tabelle -- bei der Platte ihre Lagen, bei der
    Querschnittsanalyse ihre Staebe und Schubwaende, beim Grundbruch die
    Faktoren der Tragfaehigkeitsformel, bei der Setzung die Schichten mit
    ihrem Anteil, beim Pfahl seine Widerstaende auf Druck und Zug. Die
    stehen erst nach dem Rechnen fest; darum die Loesung.
    Was je Art, sagt :data:`ANGABEN` -- bis 2026-10-25 wurde die Art durch
    Probieren gefunden, ein Register nach dem anderen.
    """
    teil = aufbau.bauteil(kennung)
    je_art = ANGABEN[teil.art.name]
    if je_art is None:
        raise ValueError(f"Die Bauteilart '{teil.art.name}' fuehrt keine Nachweise und hat "
                         f"keine Nachweistabelle.")
    return je_art(teil, loesung)


def _befund(teil, feld: str, loesung: Loesung):
    """Der Befund seines Nachweises in diesem Feld -- ``None``, wenn der Lauf ihn nicht hat."""
    nachweise = teil.im_feld(feld)
    return loesung.befunde.get(nachweise[0].id) if nachweise else None


def _grundbruchangaben(teil, loesung: Loesung) -> Angaben:
    befund = _befund(teil, "grundbruch", loesung)
    return (fundament.angaben(teil.objekt, loesung.werte),
            grundbruch.faktortabelle(befund) if befund is not None else None)


def _durchstanzangaben(teil, loesung: Loesung) -> Angaben:
    befund = _befund(teil, "durchstanzen", loesung)
    return (durchstanzen.angaben(teil.objekt, loesung.werte),
            durchstanzen.kennwerttabelle(befund) if befund is not None else None)


def _setzungsangaben(teil, loesung: Loesung) -> Angaben:
    befund = _befund(teil, "setzung", loesung)
    return (setzung.angaben(teil.objekt, loesung.werte),
            setzung.schichttabelle(teil.objekt, loesung.werte, befund)
            if befund is not None else None)


def _fundamentangaben(teil, loesung: Loesung) -> Angaben:
    befund = loesung.befunde.get(teil.objekt.rechnung.id)
    return (fundamentuebersicht.angaben(teil.objekt, loesung.werte),
            fundamentuebersicht.sohltabelle(teil.objekt, befund) if befund is not None else None)


def _stuetzmauerangaben(teil, loesung: Loesung) -> Angaben:
    befund = loesung.befunde.get(teil.objekt.rechnung.id)
    return (stuetzmaueruebersicht.angaben(teil.objekt, loesung.werte),
            stuetzmaueruebersicht.sohltabelle(befund) if befund is not None else None)


def _verbindungsangaben(teil, loesung: Loesung) -> Angaben:
    befund = loesung.befunde.get(teil.objekt.rechnung.id)
    return (verbindungsuebersicht.angaben(teil.objekt, loesung.werte),
            verbindungsuebersicht.krafttabelle(
                teil.objekt, befund, teil.aus_system.verborgen() if teil.aus_system else frozenset())
            if befund is not None and befund.bereit else None)


def _pfahlangaben(teil, loesung: Loesung) -> Angaben:
    aussen = _befund(teil, "pfahl_aussen", loesung)
    innen = _befund(teil, "pfahl_innen", loesung)
    return (pfahluebersicht.angaben(teil.objekt, loesung.werte),
            pfahluebersicht.widerstandstabelle(aussen, innen)
            if aussen is not None or innen is not None else None)


def _mauerwerkangaben(teil, loesung: Loesung) -> Angaben:
    # Ein Urteil der Wand setzt ihren Befund voraus: ihre Nachweise lesen ihn.
    befund = loesung.befunde[teil.objekt.rechnung.id]
    return (mauerwerkuebersicht.angaben(befund),
            mauerwerkuebersicht.wertetabelle(teil.objekt, befund))


def _boeschungsangaben(teil, loesung: Loesung) -> Angaben:
    # Ein Urteil der Böschung setzt ihren Befund voraus: ihr Nachweis liest ihn.
    befund = loesung.befunde[teil.objekt.rechnung.id]
    return boeschung.angaben(befund), boeschung.gleittabelle(befund)


def _erdbebenangaben(teil, loesung: Loesung) -> Angaben:
    befund = _befund(teil, "erdbeben", loesung)
    return (ersatzkraft.angaben(teil.objekt, loesung.werte),
            ersatzkraft.kraefte(befund) if befund is not None and befund.richtungen else None)


#: Je Bauteilart, nach ihrem Namen, was ueber ihrer Tabelle steht. Ein
#: Balkensystem hat keine Nachweise und keine Tabelle -- auch das steht hier
#: (``None``). Dass jede Art hier steht, prueft tests/test_bauteilarten.py;
#: beim Laden ginge es nicht, der Bericht laedt vor den Bauteilarten.
ANGABEN: Dict[str, Optional[Callable[[Any, Loesung], Angaben]]] = {
    "platte": lambda teil, loesung: (plattenangaben(teil.objekt),
                                     bewehrungsuebersicht(teil.objekt, loesung.werte)),
    "querschnittsanalyse": lambda teil, loesung: teil.objekt.angaben(),
    "schnee_wind": None,
    "balkensystem": None,
    "balkensystem3d": None,
    "balkensystem_analytisch": None,
    "decke": None,
    "durchstanzen": _durchstanzangaben,
    "fachwerkmodell": None,
    "mauerwerk": _mauerwerkangaben,
    "grundbruch": _grundbruchangaben,
    "setzung": _setzungsangaben,
    "einzelfundament": _fundamentangaben,
    "streifenfundament": _fundamentangaben,
    "pfahl": _pfahlangaben,
    "boeschung": _boeschungsangaben,
    "erddruck": None,
    "stuetzmauer": _stuetzmauerangaben,
    "verbindung": _verbindungsangaben,
    "erdbeben": _erdbebenangaben,
}


def kennzahlen(aufbau: "Aufbau", kennung: str,
               loesung: Loesung) -> List[Tuple[Kennzahl, Wert]]:
    """
    Die Kennzahlen eines Bauteils mit ihren Werten, wie Zusammenfassung und
    Bericht sie zeigen -- bei der Platte Bewehrungsmass und Distanzhalter, die
    Vergroesserungsfaktoren omega_w und omega_w', die Eckwerte der
    Handrechnung und der Querkraftwiderstand bei N_Ed = 0 (Benutzer,
    2026-10-16). Welche es gibt und wie sie heissen, sagen ihre Erzeuger
    (:attr:`~opencivil.projekt.aufbau.kern.Bauteil.kennzahlen`). Was dieser
    Lauf nicht gerechnet hat, fehlt: ein Teillauf rechnet nur sein Bauteil.
    """
    return [(k, loesung.werte[k.definition.id]) for k in aufbau.bauteil(kennung).kennzahlen
            if k.definition.id in loesung.werte]


def kennzahlentabelle(zeilen: Sequence[Tuple[Kennzahl, Wert]]) -> TabellenBlock:
    """Die Kennzahlen als Tabelle des Berichts: Beschriftung, Zeichen, Wert."""
    return TabellenBlock(
        kopf=[T("Kennzahl"), T("Zeichen"), T("Wert")],
        zeilen=[[k.beschriftung, Mathe(wert.symbol),
                 Mathe(k.text(wert) + wert.einheit.als_latex())]
                for k, wert in zeilen],
        titel=T("Kennzahlen"), ausrichtung="llr")


def schubfluss(aufbau: "Aufbau", kennung: str,
               loesung: Loesung) -> Tuple[Optional[TabellenBlock], List[str]]:
    """
    Der Schubfluss einer Querschnittsanalyse, wie Zusammenfassung und Bericht
    ihn zeigen (Benutzer, 2026-11-27): je Schnitt und Fall eine Zeile mit
    b_i, v und τ -- ohne Ergebnis «–» -- und darunter die Saetze, warum ein
    Schnitt nichts abtrennt oder ein Fall keinen Schubfluss hat
    (:class:`~opencivil.nachweis.qa_schubfluss.SchubflussQA`). Ohne Schnitt
    und Fall nichts, ebenso, was dieser Lauf nicht gerechnet hat.
    """
    sf = aufbau.bauteil(kennung).schubfluss
    befund = loesung.befunde.get(sf.id) if sf is not None else None
    if befund is None:
        return None, []
    saetze = sf.ohne + [T("Lastfall «{name}»: kein Schubfluss. {grund}", name=name, grund=grund)
                        for name, grund in befund.gruende.items()]
    if not sf.zeilen:
        return None, saetze

    def zahl(d: WertDef) -> Zelle:
        wert = loesung.werte[d.id]
        return "–" if math.isnan(wert.groesse.si) else Mathe(wert.formatiert())

    return TabellenBlock(
        kopf=[T("Schnitt"), T("Lastfall"), Mathe(r"b_i\ [\mathrm{mm}]"),
              Mathe(r"v\ [\mathrm{kN/m}]"), Mathe(r"\tau\ [\mathrm{N/mm^2}]")],
        zeilen=[[z.schnitt, z.fall, zahl(z.b_i), zahl(z.v), zahl(z.tau)] for z in sf.zeilen],
        titel=T("Schubfluss"), ausrichtung="llrrr"), saetze


Produkte = Tuple[Optional[TabellenBlock], List[Meldung]]


def produkte(aufbau: "Aufbau", kennung: str, loesung: Loesung) -> Produkte:
    """
    Die Produkte eines Bauteils, wie Zusammenfassung und Bericht sie zeigen
    (Plan vom 2026-11-27): eine Stueckliste mit Massen, Menge und Quelle und
    darunter, was zu ihr zu sagen ist -- rot, was eine Regel des Herstellers
    verletzt. Was je Art, sagt :data:`PRODUKTE`; die meisten Arten haben
    keine. Was dieser Lauf nicht gerechnet hat, fehlt.
    """
    teil = aufbau.bauteil(kennung)
    je_art = PRODUKTE.get(teil.art.name)
    return je_art(teil, loesung) if je_art is not None else (None, [])


def _mauerwerkprodukte(teil, loesung: Loesung) -> Produkte:
    befund = loesung.befunde.get(teil.objekt.rechnung.id)
    return mauerwerkuebersicht.produkttabelle(befund) if befund is not None else (None, [])


#: Je Bauteilart, nach ihrem Namen, woher ihre Produkte kommen. Die Leisten
#: des Durchstanzens stehen in dessen Herleitung, als Vorschlag.
PRODUKTE: Dict[str, Callable[[Any, Loesung], Produkte]] = {
    "mauerwerk": _mauerwerkprodukte,
}


def plattenangaben(qs: Plattenquerschnitt) -> GleichungBlock:
    """
    Beton, Betonstahl, Dicke und betrachtete Breite -- eine Zeile ueber der
    Tabelle.

    Der Betonstahl steht hier einmal, nicht in jeder Zeile der Bewehrung
    (Benutzer, 2026-11-25): eine Platte hat einen fuer alle Lagen und die
    Buegel (:class:`~opencivil.projekt.platte.PlattenEintrag`). Haelt der
    Rechenkern verschiedene, nennt die Zeile alle. Die Breite in y steht nur
    da, wenn sie von der eingegebenen abweicht. Sonst waere es bei jeder
    Platte dieselbe Zahl zweimal.
    """
    buegel = qs.querkraftbewehrung if qs.hat_buegel else None
    stahle = dict.fromkeys([lage.stahl.name for lage in qs.lagen if lage.stahl]
                           + ([buegel.stahl.name] if buegel and buegel.stahl else []))
    teile = [als_text(T("Beton {name}", name=qs.beton.name))]
    if stahle:
        # Die Namen der Stähle sind Namen, keine Sätze.
        teile.append(als_text(T("Betonstahl {namen}", namen=", ".join(stahle))))
    teile += [rf"h = {qs.h.als_latex(0, MM)}", rf"b_x = {qs.b.als_latex(0, MM)}"]
    if abs(qs.b.si - BREITE_Y_MM / 1000.0) > 1e-9:
        teile.append(rf"b_y = {Groesse(BREITE_Y_MM, MM).als_latex(0, MM)}")
    return GleichungBlock(latex=formeltext(teile, r" \qquad "), titel=T("Angaben zur Platte"))


def bewehrungsuebersicht(qs: Plattenquerschnitt, werte: Dict[str, Wert]) -> TabellenBlock:
    """
    Überdeckungen und Lagen, wie man die Platte im Schnitt sieht.

    Von oben nach unten gelesen: obere Überdeckung, 4. bis 1. Lage, untere
    Überdeckung. Dieselbe Folge wie in der Eingabemaske -- wer beides
    nebeneinander hat, soll nicht umdenken müssen.

    Grundbewehrung und Zulage stehen in einer Zeile, getrennt durch ``+`` --
    die Lage ist eine Lage, auch wenn sie aus zwei Posten besteht. Daneben
    ihr Querschnitt A_s ueber die Breite ihres Streifens, b_x fuer eine Lage
    in x, b_y fuer eine in y, Grund und Zulage zusammen, aus dem
    Lagenaufbau; den Stahl nennt :func:`plattenangaben` einmal darueber
    (Benutzer, 2026-11-25 -- bis dahin stand er in jeder Zeile). Zuletzt
    die Höhe ihrer Stabachse über der Unterkante, ``h - z`` aus dem
    Lagenaufbau (Benutzer, 2026-10-16); liegen Grund und Zulage verschieden
    hoch, beide, getrennt durch ``/``.
    """
    strich = "–"
    tiefen: Dict[int, List[float]] = {}
    flaechen: Dict[int, float] = {}
    for q in qs.posten:
        if q.z_def.id in werte:
            tiefen.setdefault(q.lage.nummer, []).append(werte[q.z_def.id].groesse.si)
        if q.as_def.id in werte:
            flaechen[q.lage.nummer] = (flaechen.get(q.lage.nummer, 0.0)
                                       + werte[q.as_def.id].groesse.si)

    def flaeche(nummer: int) -> Zelle:
        if nummer not in flaechen:
            return strich
        return Mathe(Groesse.aus_si(flaechen[nummer], MM2).formatiert(0))

    def hoehe(nummer: int) -> Zelle:
        zahlen = [Groesse.aus_si(qs.h.si - z, MM).formatiert(1) for z in tiefen.get(nummer, [])]
        return Mathe(" / ".join(dict.fromkeys(zahlen))) if zahlen else strich

    def menge(posten) -> str:
        if not posten.vorhanden:
            return ""
        durchmesser = rf"\varnothing {posten.durchmesser.formatiert(0)}"
        if posten.ueber_abstand:
            return rf"{durchmesser}@{posten.abstand.formatiert(0)}"
        return rf"{posten.anzahl:g} \times {durchmesser}"

    zeilen: List[List[Zelle]] = [[
        T("Überdeckung oben"), strich,
        Mathe(qs.ueberdeckung_oben.als_latex(0, MM)), strich, strich]]
    for lage in reversed(qs.lagen):
        posten = [menge(lage.grund), menge(lage.zulage)]
        vorhanden = [t for t in posten if t]
        zeilen.append([
            T("{lage.nummer}. Lage", lage=lage),
            lage.richtung.value,
            Mathe(" + ".join(vorhanden)) if vorhanden else strich,
            flaeche(lage.nummer) if vorhanden else strich,
            hoehe(lage.nummer) if vorhanden else strich,
        ])
    zeilen.append([T("Überdeckung unten"), strich,
                   Mathe(qs.ueberdeckung_unten.als_latex(0, MM)), strich, strich])

    # Die Bügel stehen am Ende und nicht in der Stapelfolge: sie sitzen über
    # die ganze Höhe und haben darin keinen Platz.
    if qs.hat_buegel:
        b = qs.querkraftbewehrung
        # Kurzform wie bei den Lagen: Durchmesser und die beiden Teilungen,
        # sonst nichts. Der Bügelquerschnitt steht in der Herleitung, wo er
        # auch hergeleitet wird -- in einer Übersicht ist er nur Ballast;
        # seine Spalte A_s bleibt darum leer (Benutzer, 2026-11-25).
        menge_y = (b.abstand_y.formatiert(0) if b.ueber_abstand_y
                   else formeltext((rf"{b.anzahl_y:g}\,", als_text(T("Stk")))))
        zeilen.append([
            T("Querkraftbewehrung"),
            "x/y",
            Mathe(formeltext((rf"\varnothing {b.durchmesser.formatiert(0)}"
                              rf"@{b.abstand_x.formatiert(0)}@", menge_y))),
            strich,
            strich,
        ])

    return TabellenBlock(
        kopf=[T("Lage"), T("Richtung"), T("Bewehrung"), Mathe(r"A_s\ [\mathrm{mm}^2]"),
              T("Höhe ab UK [mm]")],
        zeilen=zeilen,
        titel=T("Bewehrung von oben nach unten"),
        ausrichtung="lllrr",
    )
