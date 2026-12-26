"""
opencivil/core/nachweis.py -- der Nachweis: Einwirkung gegen Widerstand, mit Urteil.

VERANTWORTUNG:
Die Berechnung, die einen Vergleich zieht und ein Urteil faellt
(:class:`Nachweis`), und was sie dafuer braucht: den Vergleich selbst mit
Erfuellungsgrad und Zeile der Herleitung (:class:`Vergleich`,
:class:`KeinVergleich` fuer Faelle ohne Vergleich), das Urteil mit seinem
Stand (:class:`NachweisUrteil`, :class:`Stand`, :class:`Fallausgang`), das
massgebende von mehreren (:func:`massgebend`), die Definition eines
Erfuellungsgrads (:func:`grad_def`) und den Befund eines Nachweises, der je
Fall rechnet (:class:`Fallbefund`).

Ein Grad, den kein Urteil traegt, ist unbeschraenkt: das setzt
:meth:`Nachweis.rechne` fuer jeden Nachweis. Was eine Berechnung allgemein
ist, steht in :mod:`opencivil.core.berechnung`; bis 2026-11-10 stand der
Nachweis dort mit, und die Datei war ueber tausend Zeilen lang.
"""

from __future__ import annotations

import math
from abc import abstractmethod
from dataclasses import dataclass, field, replace
from typing import (
    Any, Callable, Dict, FrozenSet, Iterable, List, Mapping, Optional, Sequence, Tuple, Union,
)

from opencivil.core import latex as tex
from opencivil.core.berechnung import Ausfuehrung, Berechnung, BerechnungsFehler, Eingaben
from opencivil.core.einheiten import EINHEITSLOS, Groesse, glatt
from opencivil.core.protokoll import Protokoll, TextBlock, TitelBlock
from opencivil.core.sprache import T, verbunden
from opencivil.core.wahl import Wahl
from opencivil.core.wert import Wert, WertDef, grad_als_text


@dataclass
class Fallbefund:
    """
    Der Befund eines Nachweises, der je Fall oder je Lage rechnet: was er
    dabei fand, in der Reihenfolge seiner Urteile.
    """

    ergebnisse: list = field(default_factory=list)


def grad_def(id: str, symbol: str, beschreibung: str, referenz: str = "") -> WertDef:
    """
    Die Definition eines Erfuellungsgrads -- fuer jeden Nachweis dieselbe.

    Frueher legte jeder Nachweis seine eigene an, mit eigener Stellenzahl, und
    die Werttabelle rundete an :func:`grad_als_text` vorbei: dort stand 0.996
    als «1», neben «nicht erfuellt».
    """
    return WertDef(id=id, symbol=symbol, einheit=EINHEITSLOS,
                   beschreibung=beschreibung, referenz=referenz,
                   erfuellungsgrad=True)


def fallgrad(basis: str, kennung: str, name: str, zeichen: str, beschreibung: str,
             referenz: str = "", *, endung: str = "erfuellungsgrad") -> WertDef:
    """
    Der Erfuellungsgrad eines Falls, nach einem Muster fuer jeden Nachweis,
    der je Fall urteilt -- je Lastfall, Kombination, Seite oder Stelle: die
    Kennung ``<basis>.<kennung>.<endung>``, das Zeichen
    ``alpha_{<zeichen>,<name>}``, der Text «<beschreibung> – <name>».
    """
    return grad_def(f"{basis}.{kennung}.{endung}", rf"\alpha_{{{zeichen},{tex.als_text(name)}}}",
                    verbunden((beschreibung, name), " – "), referenz)


def grade_je_fall(basis: str, faelle: Iterable[Any], zeichen: str, beschreibung: str,
                  referenz: str = "", *, endung: str = "erfuellungsgrad") -> Dict[str, WertDef]:
    """
    Je Fall sein Erfuellungsgrad (:func:`fallgrad`), unter seinem Namen --
    ein Fall hat ``name`` und ``kennung``. Bis 2026-12-10 schrieb jeder
    Nachweis das Muster selbst, an 28 Stellen.
    """
    return {f.name: fallgrad(basis, f.kennung, f.name, zeichen, beschreibung, referenz,
                             endung=endung)
            for f in faelle}


class Stand(Wahl):
    """
    Wie ein Nachweis ausging: einer von vier Staenden, je mit seinem Wort,
    ob statt des Grads ein Strich steht, und seinem Rang -- von mehreren
    Urteilen ist das mit dem kleinsten massgebend (:func:`massgebend`). Der
    Text des Stands geht so an die Oberflaeche, ``"verfehlt"``, und ihre
    Klassen heissen nach ihm, ``ist-verfehlt``.

    Bis 2026-12-10 trug ein Urteil dafuer drei Schalter, ``erfuellt``,
    ``offen`` und ``ohne_nachweis``. Sie liessen Unmoegliches zu, und jede
    Stelle, die ein Urteil las, setzte den Stand selbst daraus zusammen --
    die Mauerwerk-App mit eigener Rangfolge, die Zeichnung der Boeschung
    aus eigener Rechnung.
    """

    VERFEHLT = "verfehlt"
    """Gefuehrt und nicht aufgegangen: rot."""

    OFFEN = "offen"
    """
    Nicht gefuehrt: nichts steht gegeneinander, weil etwas fehlt
    (:data:`NICHT_FUEHRBAR`) -- kein Produkt passt in die Platte, auf der
    gezogenen Seite liegt keine Bewehrung. Nicht erfuellt, aber auch nicht
    verfehlt: grau, mit «–» statt des Grads (Benutzer, 2026-11-27; bis
    dahin rot mit 0.00).
    """

    ERFUELLT = "erfuellt"
    """Gefuehrt und aufgegangen: gruen."""

    OHNE = "ohne"
    """
    Nichts nachzuweisen: nichts wirkt ein, oder nichts, was der Widerstand
    begrenzt -- kein Druck beim Knicken (:data:`UNBESCHRAENKT`). Der Satz
    dazu steht als Hinweis unter der Tabelle, «Keine Einwirkung → kein
    Nachweis.»; in ihr ein Strich statt des Grads, weder gruen noch grau.
    Bis 2026-12-03 stand dort «∞» und «erfüllt», gegen die Regel vom
    2026-11-19. Es zaehlt als erfuellt: am Gesamturteil aendert es nichts.
    """

    @property
    def wort(self) -> str:
        """«nicht erfüllt», «nicht geführt», «erfüllt» oder «kein Nachweis» -- an jeder Stelle dasselbe."""
        return {Stand.VERFEHLT: T("nicht erfüllt"), Stand.OFFEN: T("nicht geführt"),
                Stand.ERFUELLT: T("erfüllt"), Stand.OHNE: T("kein Nachweis")}[self]

    @property
    def erfuellt(self) -> bool:
        """Ob er aufgeht: erfuellt, oder es gab nichts nachzuweisen -- was sich nicht fuehren liess, nicht."""
        return self in (Stand.ERFUELLT, Stand.OHNE)

    @property
    def strich(self) -> bool:
        """Ob statt des Grads ein Strich steht: wo nichts gegeneinander stand."""
        return self in (Stand.OFFEN, Stand.OHNE)

    @property
    def rang(self) -> int:
        """Wie schwer er wiegt, 0 am schwersten -- die Folge oben."""
        return [*Stand].index(self)

    @staticmethod
    def verglichen(erfuellt: bool) -> "Stand":
        """Der Stand eines Vergleichs: erfuellt oder verfehlt."""
        return Stand.ERFUELLT if erfuellt else Stand.VERFEHLT


@dataclass(frozen=True)
class Vergleich:
    """
    Was ein Nachweis gegeneinander haelt: die Einwirkung gegen den Widerstand.

    Die Regeln dazu stehen hier, fuer jeden Nachweis dieselben. Der
    Erfuellungsgrad ist R / E: um welchen Faktor die Einwirkung noch wachsen
    duerfte. Der Widerstand gibt die Richtung vor, in der begrenzt wird; wirkt
    nichts in dieser Richtung -- E ist null oder wirkt ihr entgegen, etwa ein
    gedrueckter Stahl unter der Grenze seiner Zugspannung --, ist der Grad
    unbeschraenkt, ∞. Erfuellt ist ein Grad ab eins.

    Bis 2026-10-25 schrieb jeder Nachweis beides selbst; zwei setzten statt ∞
    eine 1e9, und in der Zusammenfassung stand «1000000000.00».
    """

    einwirkung: Wert
    widerstand: Wert

    entscheid: Optional[bool] = None
    """
    Das Urteil, wo nicht der Grad entscheidet, sondern die Geometrie: bei
    Biegung mit Normalkraft, ob die Einwirkung innerhalb der Resistenzlinie
    liegt -- der Grad misst dort nur, wie weit. Sonst ``None``.
    """

    @property
    def grad(self) -> float:
        e, r = self.einwirkung.groesse.si, self.widerstand.groesse.si
        if e == 0.0 or e * r < 0.0:
            return math.inf
        return abs(r) / abs(e)

    @property
    def erfuellt(self) -> bool:
        return self.grad >= 1.0 if self.entscheid is None else self.entscheid

    @property
    def stand(self) -> Stand:
        return Stand.verglichen(self.erfuellt)

    def benannt(self, *, einwirkung: Optional[Wert] = None,
                widerstand: Optional[Wert] = None) -> "Vergleich":
        """
        Derselbe Vergleich unter anderen Zeichen -- in der Tabelle steht der
        Widerstand mit seiner Bedingung, ``M_Rd,x(N_Ed = -300 kN)``, in der
        Herleitung kurz. Die Zahlen bleiben; wer andere unterschiebt, bekommt
        einen Fehler.
        """
        neu = replace(self, einwirkung=einwirkung or self.einwirkung,
                      widerstand=widerstand or self.widerstand)
        if (neu.einwirkung.groesse.si, neu.widerstand.groesse.si) != (
                self.einwirkung.groesse.si, self.widerstand.groesse.si):
            raise ValueError("Ein Vergleich unter anderen Zeichen behält seine Zahlen.")
        return neu

    def bedingung(self, p: Protokoll, titel: str) -> None:
        """«E ≤ R» als Zeile, ohne Urteil -- das steht in der Zeile des Grads (:meth:`zeile`)."""
        p.gleichung(tex.bedingung(tex.angabe(self.einwirkung), r"\le", tex.angabe(self.widerstand),
                                  self.erfuellt), titel=titel)

    def zeile(self, p: Protokoll, definition: WertDef) -> None:
        """
        Die Zeile mit dem Erfuellungsgrad und dem Urteil -- in jedem Nachweis
        dieselbe Form, Widerstand durch Einwirkung, «⇒ erfüllt» dahinter.
        Bis 2026-11-20 stand das Urteil je nach Nachweis hier oder in der
        Zeile davor, entschieden von zwei Schaltern mit entgegengesetzter
        Vorgabe; in «Sprödes Versagen je Richtung» stand darum keines.

        Der Grad setzt sich selbst (:func:`grad_als_text`). Stuende im Nenner
        eine Null, bleibt es bei den Symbolen. Ohne Normverweis -- den traegt
        die Zeile, aus der Widerstand und Einwirkung kommen.
        """
        widerstand, einwirkung = self.widerstand, self.einwirkung
        if einwirkung.formatiert() == "0":
            vorlage, eingaben = rf"\frac{{{widerstand.symbol}}}{{{einwirkung.symbol}}}", {}
        else:
            vorlage, eingaben = r"\frac{@R}{@E}", {"R": widerstand, "E": einwirkung}
        p.formel(definition.belegen(Groesse(self.grad, EINHEITSLOS)), vorlage, eingaben,
                 titel=T("Erfüllungsgrad"), referenz="",
                 nachsatz=tex.folgerung(self.erfuellt))


@dataclass(frozen=True)
class KeinVergleich:
    """
    Der Ausgang eines Falls, in dem nichts gegeneinander steht, mit seinem
    Stand: der Nachweis liess sich nicht fuehren (:data:`NICHT_FUEHRBAR`) --
    es fehlt der Widerstand, etwa an einer Lage ohne Bewehrung --, es gibt
    nichts zu begrenzen (:data:`UNBESCHRAENKT`), etwa ohne Druck beim
    Knicken, oder das Bauteil kann gar nicht, was verlangt ist
    (:data:`VERFEHLT`). Was sich trotzdem zeigen laesst, darf mitkommen.
    Der Grad folgt aus dem Stand: unbeschraenkt, wo er aufgeht, sonst null.
    """

    stand: Stand
    einwirkung: Optional[Wert] = None
    widerstand: Optional[Wert] = None

    @property
    def grad(self) -> float:
        return math.inf if self.stand.erfuellt else 0.0

    @property
    def erfuellt(self) -> bool:
        return self.stand.erfuellt


NICHT_FUEHRBAR = KeinVergleich(Stand.OFFEN)
UNBESCHRAENKT = KeinVergleich(Stand.OHNE)

#: Ein Fall, der ohne Vergleich nicht aufgeht: es fehlt nichts, aber das
#: Bauteil kann nicht, was verlangt ist -- etwa Zug in unbewehrtem
#: Mauerwerk. Rot mit dem Grad 0, nicht grau wie :data:`NICHT_FUEHRBAR`:
#: so uebersieht man ihn nicht (Benutzer, 2026-12-03).
VERFEHLT = KeinVergleich(Stand.VERFEHLT)

#: Der Grund zu :data:`UNBESCHRAENKT`, wo nichts einwirkt -- fuer jeden
#: Nachweis derselbe Satz statt «erfüllt, ∞» (Benutzer, 2026-11-19).
OHNE_EINWIRKUNG = T("Keine Einwirkung → kein Nachweis.")

#: Wie ein Fall ausgeht: verglichen, oder ohne Vergleich.
Ausgang = Union[Vergleich, KeinVergleich]


@dataclass(kw_only=True)
class Fallausgang:
    """
    Wie ein Fall ausging und warum -- und was ein Fallergebnis daraus liest,
    fuer Herleitung, Diagramme und Urteil dieselben Zahlen. Die Erben fuehren
    ihre eigenen Felder davor; diese beiden setzt man mit Namen. Bis
    2026-11-21 fuehrte jeder Erbe sie selbst, zehnmal gleich.
    """

    ausgang: Ausgang = NICHT_FUEHRBAR
    """Was gegeneinander steht -- nicht fuehrbar, bis der Fall etwas findet."""

    begruendung: str = ""
    """Der Satz zum Urteil."""

    weitere: Tuple[NachweisUrteil, ...] = ()
    """
    Die Urteile weiterer Fragen desselben Falls -- die Verduebelung neben
    Biegung und Normalkraft. :meth:`Teilnachweis.je_teil` reiht sie hinter
    das Urteil des Falls.
    """

    @property
    def machbar(self) -> bool:
        """Ob etwas gegeneinander steht."""
        return isinstance(self.ausgang, Vergleich)

    @property
    def erfuellt(self) -> bool:
        return self.ausgang.erfuellt

    @property
    def erfuellungsgrad(self) -> float:
        return self.ausgang.grad

    @property
    def stand(self) -> Stand:
        """
        Wie der Fall ausging -- in Tabelle, Zusammenfassung und Bild derselbe
        Stand. Bis 2026-12-11 setzten die Bilder ihn aus ``erfuellt`` selbst
        zusammen, und ein Fall, der sich nicht fuehren liess, stand dort rot.
        """
        return self.ausgang.stand

    def schluss(self, p: Protokoll, ziel: WertDef) -> None:
        """
        Die letzte Zeile des Falls in der Herleitung: wo verglichen ist, der
        Erfuellungsgrad ``ziel`` mit «⇒ erfüllt»; sonst der Grund -- als Satz,
        wo es nichts zu pruefen gibt, als Hinweis, wo etwas fehlt oder nicht
        aufgeht. Bis 2026-12-11 eine Funktion der Analyse; der M-N-Nachweis
        der Platte schrieb seinen Grund dafuer zweimal.
        """
        if self.machbar:
            self.ausgang.zeile(p, ziel)
        elif self.stand is Stand.OHNE:
            p.text(self.begruendung)
        else:
            p.hinweis(self.begruendung)


@dataclass(frozen=True)
class NachweisUrteil:
    """
    Ergebnis eines Nachweises.

    ``erfuellungsgrad`` ist das Verhaeltnis Widerstand/Einwirkung: um welchen
    Faktor die Einwirkung noch wachsen duerfte. Werte ab 1 bedeuten erfuellt.

    Bewusst nur diese eine Kennzahl -- die Ausnutzung als Kehrwert waere
    dieselbe Aussage in anderer Richtung und muesste an jeder Stelle mitgepflegt
    und mitgelesen werden.
    """

    stand: Stand
    """Wie er ausging -- gesetzt von :meth:`Nachweis.urteil` aus dem Ausgang."""

    erfuellungsgrad: Groesse
    name: str = ""
    """
    Wie das Urteil heisst: Langname, Richtung und Fall, «Biegung und
    Normalkraft x – Feld». Gestempelt von :meth:`Nachweis.rechne` aus
    :attr:`langname` und :attr:`fall` -- ein Nachweis baut ihn nicht selbst.
    Frueher tat das jeder, und jeder etwas anders («M-N-Nachweis x – Feld»,
    «Duktilität – 2. Lage», «Stahlspannung (Rissbreite) x – …»).
    """

    begruendung: str = ""
    einwirkung: Optional[Wert] = None
    widerstand: Optional[Wert] = None

    art: str = ""
    """
    Kurzzeichen der Nachweisart -- ``M-N`` oder ``V``.

    Zusammen mit :attr:`fall` ergibt es die knappe Bezeichnung fuer die
    Zusammenfassung. Getrennt gefuehrt und nicht aus :attr:`name`
    herausgeschnitten: den langen Namen zu zerlegen hiesse, aus Anzeigetext auf
    Bedeutung zu schliessen -- genau der Fehler, der die Nachweise mehrerer
    Platten schon einmal in dieselbe Tabelle gepackt hat.
    """

    langname: str = ""
    """
    Die Nachweisart ausgeschrieben -- ``Biegung und Normalkraft (x)``.

    Steht in der Zusammenfassung in einer eigenen Spalte neben
    :attr:`fall`. Sie wird hier gefuehrt und nicht in der Schnittstelle aus
    :attr:`art` nachgeschlagen: eine Tabelle von Kuerzeln auf Klartext waere
    eine zweite Stelle, an der jeder neue Nachweis eingetragen werden muss --
    und die eine, die man vergisst.

    Die Tragrichtung gehoert hier hinein, wo eine da ist. In der Zeile steht
    sie sonst nirgends, und zwei Kombinationen gleichen Namens in x und y
    saehen in der Tabelle gleich aus.
    """

    fall: str = ""
    """
    Bezeichnung dieses einen Falls -- der eingestellte Name, wo es einen gibt.

    Bei einer Einwirkungskombination ist das ihr Name, bei einem Nachweis je
    Lage die Lage. Ohne Richtung: die steht in :attr:`langname`.
    """

    hinweis: str = ""
    """
    Was in der Zusammenfassung sichtbar dabeistehen muss.

    Fuer den Fall, dass sich gar kein Widerstand bestimmen liess -- keine
    Bewehrung auf der gezogenen Seite, eine Buegeldefinition ohne Bezug in
    dieser Richtung, eine Lage, die es nicht gibt. Dann steht in der Tabelle
    eine Null oder ein Strich, und eine Null erklaert sich nicht von selbst.

    Getrennt von :attr:`begruendung`: die traegt jedes Urteil, auch das
    erfuellte, und gehoert in den Tooltip. Dieses Feld setzt nur, wer etwas zu
    melden hat -- die Pruefung weiss es, die Schnittstelle soll es nicht aus
    einer Null erraten muessen.
    """

    ziel: str = ""
    """
    Wert-ID des Erfuellungsgrads, der dieses Urteil traegt.

    Das Ziel, mit dem sich genau dieser Nachweis samt allem, was er braucht,
    nachrechnen laesst -- das Auge in der Zusammenfassung. Gesetzt von der
    Pruefung: nur sie weiss, welcher ihrer Grade zu welchem Fall gehoert.
    """

    sammel: bool = False
    """
    Ob dieses Urteil eines von mehreren zur selben Frage ist.

    Die Nachweise, die je Bewehrungslage rechnen, faellen ein Urteil je Lage.
    Beantwortet ist die Frage aber von der schlechtesten: geht die auf, gehen
    die anderen erst recht auf. In Tabelle und Bericht steht darum nur sie --
    siehe :attr:`Loesung.gefuehrte_urteile`.

    Gerechnet und *gezaehlt* werden trotzdem alle. Die Bewehrungssuche misst
    ihren Fortschritt an der Summe der Rueckstaende; saehe sie nur das
    Minimum, stuende sie, sobald zwei Lagen gleich schlecht sind -- kein
    einzelner Schritt hebt dann das Minimum, und die Suche gaebe auf, obwohl
    der naechste Durchmesser offensichtlich hilft.
    """

    frage: str = ""
    """
    Welche Frage seines Nachweises es beantwortet, wo der mehrere hat -- am
    Fundament je Kombination eine, beantwortet von der Richtung x oder y,
    die schlechter abschneidet. Zusammengezogen wird je Nachweis und Frage
    (:attr:`sammel`); leer: der Nachweis hat nur eine.
    """

    still: bool = False
    """
    Ob dieses Urteil aus einem ausgeschalteten Nachweis stammt.

    Es zaehlt dann nicht in der Zusammenfassung und nicht im Gesamturteil --
    sichtbar wird es nur als Hinweis darunter, und auch nur, wenn es nicht
    aufgeht.
    """

    raum: str = ""
    """
    Namensraum des Nachweises, der dieses Urteil gefaellt hat.

    Wird von :meth:`Nachweis.rechne` gesetzt, nicht beim Erzeugen -- so kann
    kein Nachweis ihn vergessen oder falsch angeben. Die Oberflaeche gruppiert
    danach; ohne ihn muesste sie aus dem Anzeigetext zurueckschliessen, welche
    Platte gemeint ist, und das geht schief, sobald zwei Platten dieselben
    Richtungen tragen.
    """

    @property
    def erfuellt(self) -> bool:
        """Ob er aufgeht -- auch ohne Nachweis; ein offener nicht (:attr:`Stand.erfuellt`)."""
        return self.stand.erfuellt

    @property
    def meldenswert(self) -> bool:
        """
        Ob dieses stille Urteil einen Hinweis wert ist.

        Nur was still ist und nicht aufgeht -- und nur, wenn sich der Nachweis
        fuehren liess (:attr:`Stand.VERFEHLT`). Ein offener (etwa an einer
        unbewehrten Lage) gibt keine Auskunft ueber die Bewehrung, sondern
        darueber, dass es keine gibt.

        Die Regel steht hier und nicht in der Schnittstelle: Tabelle,
        Konsolenbericht und LaTeX-Dokument stellen dieselbe Frage, und drei
        Antworten darauf waeren drei Gelegenheiten, auseinanderzulaufen.
        """
        return self.still and self.stand is Stand.VERFEHLT

    def gradtext(self, *, latex: bool = False) -> str:
        """
        Der Erfuellungsgrad als Text -- siehe :func:`grad_als_text`; offen
        und ohne Nachweis ein Strich (:attr:`Stand.strich`).
        """
        if self.stand.strich:
            return r"\text{–}" if latex else "–"
        return grad_als_text(self.erfuellungsgrad.si, self.erfuellt, latex=latex)

    def __str__(self) -> str:
        urteil = T("NICHT erfüllt") if self.stand is Stand.VERFEHLT else self.stand.wort
        return T("{name}: {urteil} (Erfüllungsgrad {grad})", name=self.name, urteil=urteil,
                 grad=self.gradtext())


def gesamturteil(urteile: Sequence[NachweisUrteil]) -> str:
    """
    Das Urteil ueber mehrere Nachweise als Satz -- in Bericht und Konsole
    derselbe: ein verfehlter macht «nicht erfüllt»; offene
    (:attr:`Stand.OFFEN`) sagen, dass sich nicht alle fuehren liessen.
    """
    staende = [u.stand for u in urteile]
    offen = staende.count(Stand.OFFEN)
    if Stand.VERFEHLT in staende:
        return T("Mindestens ein Nachweis ist nicht erfüllt.")
    if staende and offen == len(staende):
        return T("Kein Nachweis liess sich führen.")
    if offen:
        return T("Nicht alle Nachweise liessen sich führen; die übrigen sind erfüllt.")
    return T("Alle geführten Nachweise sind erfüllt.")


def standsatz(staende: Iterable[Stand]) -> str:
    """
    Wie viele Nachweise nicht aufgehen: «3 Nachweise, alle erfüllt», «1 von 4
    Nachweisen nicht erfüllt, 1 nicht geführt», «kein Nachweis». Wo nichts
    nachzuweisen war (:attr:`Stand.OHNE`), zaehlt nicht mit.
    """
    gezaehlt = [s for s in staende if s is not Stand.OHNE]
    gesamt, verfehlt, offen = len(gezaehlt), gezaehlt.count(Stand.VERFEHLT), gezaehlt.count(Stand.OFFEN)
    if not gesamt:
        return Stand.OHNE.wort
    if gesamt == 1:
        return (T("1 Nachweis, nicht erfüllt") if verfehlt else
                T("1 Nachweis, nicht geführt") if offen else T("1 Nachweis, erfüllt"))
    if verfehlt:
        satz = T("{n} von {gesamt} {gesamt:Nachweis|Nachweisen} nicht erfüllt", n=verfehlt,
                 gesamt=gesamt)
        return verbunden([satz, T("{n} nicht geführt", n=offen)], ", ") if offen else satz
    if offen:
        return T("{n} von {gesamt} {gesamt:Nachweis|Nachweisen} nicht geführt", n=offen,
                 gesamt=gesamt)
    return T("{n} Nachweise, alle erfüllt", n=gesamt)


def massgebend(urteile: Iterable[NachweisUrteil]) -> Optional[NachweisUrteil]:
    """
    Das Urteil, das von mehreren gilt: das mit dem kleinsten Rang seines
    Stands (:attr:`Stand.rang`) -- ein verfehltes vor einem offenen, vor
    einem erfuellten, vor einem ohne Nachweis --, im selben Stand das mit
    dem kleinsten Grad, bei gleichem das erste. None ohne eines.

    Bis 2026-12-10 ordnete nur die Mauerwerk-App nach dem Stand; der Rest
    nahm den kleinsten Grad, und ein offenes Urteil, Grad null, verdeckte
    dort ein verfehltes.
    """
    return min(urteile, key=lambda u: (u.stand.rang, glatt(u.erfuellungsgrad.si)), default=None)


@dataclass(frozen=True)
class Sammlung:
    """
    Faelle, die ein Nachweis alle rechnet, von denen er aber nur den
    massgebenden zeigt -- die Stellen eines Balkensystems, dessen
    Kombinationen sich selbst bilden, sind rasch hundert. Gesetzt vom
    Aufbau (:attr:`Nachweis.sammlung`), denn der Nachweis weiss nicht, woher
    seine Faelle kommen.
    """

    namen: FrozenSet[str]
    satz: Callable[[int], str]
    """Zur Zahl der gerechneten Faelle der Satz, der beim massgebenden steht."""


class Nachweis(Berechnung):
    """
    Vergleicht Einwirkung und Widerstand und faellt ein Urteil.

    Unterklassen implementieren :meth:`pruefe` statt :meth:`rechne`. Die
    Urteile gehen mit der :class:`Ausfuehrung` in die Loesung
    (:attr:`~opencivil.core.rechenwerk.Loesung.urteile`) -- der Bericht baut
    daraus die Nachweistabelle. Am Objekt bleibt nichts: es beschreibt den
    Nachweis, die Loesung haelt fest, wie er ausging.
    """

    still: bool = False
    """
    Ob der Nachweis mitrechnet, ohne in die Herleitung zu kommen.

    Ausgeschaltete Nachweise verschwinden nicht, sie werden still: gerechnet
    wird weiter, in der Zusammenfassung stehen sie nicht, und wenn einer von
    ihnen nicht aufgeht, steht darunter ein Hinweis. Das ist der Unterschied
    zwischen «interessiert mich gerade nicht» und «gilt nicht» -- und nur das
    erste trifft auf einen Schalter zu, den jemand umgelegt hat.
    """

    LANGNAME: str = ""
    """
    Wie der Nachweis in der Zusammenfassung heisst, Spalte «Nachweis».
    Leer: sein Thema.

    Getrennt vom Thema, weil beide anders ordnen. Die Formelsammlung ordnet
    nach dem, was gerechnet wird -- «Zwängung auf Biegung». Die
    Zusammenfassung ordnet nach der Frage, die beantwortet wird -- «Risse:
    Zwängung Biegung», bei den anderen Rissnachweisen.
    """

    @property
    def langname(self) -> str:
        return self.LANGNAME or self.thema

    ART: str = ""
    """Das Kurzzeichen der Nachweisart in jedem Urteil -- siehe :attr:`NachweisUrteil.art`."""

    sammlung: Optional[Sammlung] = None
    """Von welchen seiner Faelle er nur den massgebenden zeigt -- ``None``: er zeigt jeden."""

    richtung = None
    """Die Tragrichtung, in der nachgewiesen wird -- ``None``, wo es keine gibt."""

    def urteilsname(self, langname: str, fall: str) -> str:
        """«Biegung und Normalkraft x – Feld»: Langname, Richtung, Fall."""
        kopf = verbunden((langname, self.richtung.value)) if self.richtung is not None else langname
        return verbunden([teil for teil in (kopf, fall) if teil], " – ")

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self.stille_faelle: set = set()
        """
        Welche einzelnen Faelle still bleiben, obwohl der Nachweis laeuft.

        Ein Nachweis deckt oft mehrere Faelle ab -- vier Lagen, mehrere
        Lastfaelle --, und eingeschaltet wird jeder fuer sich. Ohne diese
        Menge haette ein einzelner Haken alle vier Lagen in die Tabelle
        gehoben; der Schalter neben den anderen dreien waere wirkungslos
        geworden, ohne es zu zeigen.

        Worauf sich die Schluessel beziehen, entscheidet der Nachweis --
        Lagennummer oder Fallname. Gefragt wird ueber :meth:`leise`, und
        gefuellt ueber :meth:`stillstellen`.
        """

    def leise(self, schluessel: Any) -> bool:
        """Ob dieser Fall nur mitrechnet: einzeln oder mit dem ganzen Nachweis."""
        return self.still or schluessel in self.stille_faelle

    def protokoll_massgebend(self, p: Protokoll,
                             urteile: Sequence[NachweisUrteil]) -> None:
        """
        Welcher Teil entscheidet, wo es mehrere gibt -- etwa zwei Lagen.

        In der Zusammenfassung steht nur der schlechteste; ohne diese Zeile
        muesste man die Zahlen der Herleitung selbst vergleichen, um zu wissen,
        welcher dort gelandet ist.
        """
        if len(urteile) >= 2:
            p.text(T("Massgebend: {fall} (kleinster Erfüllungsgrad).", fall=massgebend(urteile).fall))

    def urteil(self, ziel: WertDef, fall: str, ausgang: Ausgang, begruendung: str, *,
               hinweis: str = "", art: str = "", langname: str = "",
               still: bool = False) -> NachweisUrteil:
        """
        Das Urteil eines Falls aus seinem Ausgang: erfuellt, Grad, Einwirkung
        und Widerstand. ``ziel`` ist der Erfuellungsgrad, der es traegt.

        Steht nichts gegeneinander, kommt der Grund als Hinweis in die
        Zusammenfassung -- dort fehlen sonst die Zahlen, und ein Strich
        erklaert sich nicht von selbst. Bis 2026-10-25 baute jeder Nachweis
        sein Urteil selbst, und «nicht fuehrbar» stand auf vier Arten da.
        """
        if not hinweis and isinstance(ausgang, KeinVergleich):
            hinweis = begruendung
        return NachweisUrteil(
            stand=ausgang.stand, erfuellungsgrad=Groesse(ausgang.grad, EINHEITSLOS),
            ziel=ziel.id, fall=fall, art=art or self.ART, langname=langname,
            begruendung=begruendung, hinweis=hinweis,
            einwirkung=ausgang.einwirkung, widerstand=ausgang.widerstand, still=still)

    @staticmethod
    def teilurteile(
        urteile: Sequence[NachweisUrteil],
    ) -> List[NachweisUrteil]:
        """
        Dieselben Urteile, jedes als Teil derselben Frage gekennzeichnet.

        Zurueck kommt alles: gezaehlt und gerechnet wird jede Lage. Erst die
        Darstellung nimmt daraus das schlechteste -- siehe
        :attr:`NachweisUrteil.sammel`.
        """
        return [replace(u, sammel=True) for u in urteile]

    def stillstellen(self, alle: Iterable[Any], laut: Iterable[Any]) -> None:
        """
        Festlegen, welche Faelle in der Herleitung stehen und welche nur
        mitrechnen.

        Sind *alle* still, schweigt der Nachweis ganz -- sonst stuende seine
        Ueberschrift samt Ansatz ueber einer Herleitung ohne einen einzigen
        Fall darunter.

        Ein Schluessel in ``laut``, den ``alle`` nicht kennt, ist ein
        Aufbaufehler und wird gemeldet. Stillschweigend uebergangen waere er
        die unangenehmste Art von Fehler: der Nachweis verschwaende aus
        Tabelle und Herleitung, ohne dass irgendwo etwas danebenstuende --
        und gesucht wuerde er dann beim Nachweis und nicht beim Tippfehler.
        """
        alle, laut = set(alle), set(laut)
        fremd = laut - alle
        if fremd:
            raise BerechnungsFehler(
                self.id,
                f"die Fälle "
                f"{', '.join(repr(f) for f in sorted(map(str, fremd)))} "
                f"sollen laut sein, kommen aber nicht vor. Bekannt sind "
                f"{', '.join(repr(f) for f in sorted(map(str, alle)))}.")
        self.stille_faelle = alle - laut
        self.still = not (alle & laut)

    @abstractmethod
    def pruefe(self, e: Eingaben, p: Protokoll) -> Ausfuehrung:
        """
        Fuehrt den Nachweis und liefert Ausgabewerte samt Urteilen -- und
        einen Befund, wo jemand nach dem Lauf mehr lesen will als Zahlen.

        :return: :class:`Ausfuehrung` mit ``{Wert-ID: Groesse}``, den Urteilen
            und dem Befund
        """

    def _nur_massgebende(self, p: Protokoll, ab: int,
                         urteile: Sequence[NachweisUrteil]) -> List[NachweisUrteil]:
        """
        Die Faelle der :attr:`sammlung` auf den massgebenden zusammenziehen,
        je Art von Urteil: die Urteile sind Teile einer Frage
        (:attr:`NachweisUrteil.sammel`) -- sind es schon alle Faelle, auch die
        uebrigen, bleibt es diese eine --, und von den Bloecken ab ``ab``
        bleiben neben denen der uebrigen Faelle nur seine, mit dem Satz, wie
        viele gerechnet sind.
        """
        namen = self.sammlung.namen
        heraus = [replace(u, sammel=True, frage=u.art)
                  if u.fall in namen and (u.frage or not u.sammel) else u for u in urteile]
        fragen: Dict[str, List[NachweisUrteil]] = {}
        for u in heraus:
            if u.fall in namen and not u.still:
                fragen.setdefault(u.frage, []).append(u)
        zeigen = {massgebend(gruppe).fall for gruppe in fragen.values()}
        anzahl = len({u.fall for gruppe in fragen.values() for u in gruppe})
        if anzahl <= len(zeigen):
            return heraus
        bloecke = p.bloecke[ab:]
        del p.bloecke[ab:]
        offen = set(zeigen)
        for block in bloecke:
            if block.fall in namen and block.fall not in zeigen:
                continue
            p.bloecke.append(block)
            if block.fall in offen and isinstance(block, TitelBlock):
                offen.discard(block.fall)
                p.bloecke.append(TextBlock(self.sammlung.satz(anzahl)))
        return heraus

    def rechne(self, e: Eingaben, p: Protokoll) -> Ausfuehrung:
        ab = len(p.bloecke)
        pruefung = self.pruefe(e, p)
        # Der Namensraum wird hier gestempelt und nicht von den Unterklassen
        # mitgegeben: er ist immer derselbe, naemlich der des Nachweises.
        # Ebenso Langname und Name, wo die Pruefung keine eigenen nennt. Still
        # ist ein Urteil, wenn der ganze Nachweis es ist oder wenn die Pruefung
        # es einzeln so gestempelt hat -- sie kennt ihre Faelle.
        urteile = []
        for u in pruefung.urteile:
            langname = u.langname or self.langname
            urteile.append(replace(
                u, raum=self.id, langname=langname,
                name=u.name or self.urteilsname(langname, u.fall),
                still=self.still or u.still))
        if self.sammlung is not None:
            urteile = self._nur_massgebende(p, ab, urteile)
        # Der Grad eines Urteils ist zugleich die Ausgabe, die es traegt: die
        # Pruefung nennt ihn einmal, im Urteil. Vorher schrieb sie ihn zweimal.
        ausgaben = {**pruefung.ausgaben, **{u.ziel: u.erfuellungsgrad for u in urteile if u.ziel}}
        # Ein Grad, den kein Urteil traegt, ist unbeschraenkt: sein Fall kam in
        # dieser Rechnung nicht vor -- eine Seite ohne Bewehrung, ein Lastfall
        # ohne Last, eine Durchstanzstelle, die keine Bewehrung braucht. Bis
        # 2026-11-09 schrieb das jede Pruefung selbst, auf drei Arten.
        unbeschraenkt = Groesse(math.inf, EINHEITSLOS)
        for d in self.ausgaben:
            if d.erfuellungsgrad and d.id not in ausgaben:
                ausgaben[d.id] = unbeschraenkt
        return replace(pruefung, ausgaben=ausgaben, urteile=tuple(urteile))

    # Ein `alle_erfuellt` gab es hier einmal. Es hatte keinen Aufrufer und
    # zaehlte die stillen Urteile mit -- also das Gegenteil von dem, was
    # `Loesung.alle_nachweise_erfuellt` sagt. Zwei gleichnamige Antworten auf
    # dieselbe Frage, von denen die unbenutzte die falsche war.


class Teilnachweis(Nachweis):
    """
    Ein Nachweis mit einem Urteil je Teil -- je Lage, je Fall, je Seite.

    Die Schleife steht hier einmal (:meth:`je_teil`): je Teil sein Ergebnis
    samt Herleitung, im Befund in der Folge der Urteile, seine Ausgaben
    (:meth:`ausgaben_des_teils`) und sein Urteil aus Ausgang und Begruendung
    (:meth:`urteil_des_teils`, :class:`Fallausgang`). Was vor der Schleife
    fuer alle Teile gilt, rechnet :meth:`pruefe` selbst und gibt es dem Teil
    mit. Bis 2026-11-21 baute jeder Nachweis die Schleife selbst, mit kleinen
    Abweichungen: der eine fuehrte den Befund mit, der andere nicht.

    Ohne eigene Angabe hat jeder Teil einen Namen (``name``) und seinen
    Erfuellungsgrad in ``d_ausnutzung`` unter diesem Namen.
    """

    TEILE_EINER_FRAGE: bool = False
    """
    Ob die Urteile Teile derselben Frage sind -- die Lagen einer Platte, die
    Seiten eines gezeichneten Querschnitts, nicht die Lastfaelle. Dann sagt
    die Herleitung, welcher Teil massgebend ist, und die Zusammenfassung
    zeigt nur ihn (:meth:`~Nachweis.teilurteile`). Welche Frage ein Teil
    beantwortet, wo es mehrere sind, sagt :meth:`frage_des_teils`.
    """

    d_ausnutzung: Dict[Any, WertDef]

    def je_teil(self, p: Protokoll, teile: Iterable[Any],
                ein_teil: Callable[[Any], Optional[Fallausgang]], *, befund: Any = None,
                ausgaben: Optional[Dict[str, Groesse]] = None) -> Ausfuehrung:
        """
        Die Schleife ueber die Teile. ``ein_teil`` rechnet einen und schreibt
        seine Herleitung; ``None`` heisst: kein Urteil fuer ihn, etwa fuer eine
        Seite ohne Bewehrung. Hinter dem Urteil eines Teils stehen die seiner
        weiteren Fragen (:attr:`Fallausgang.weitere`). ``befund`` fuehrt die
        Ergebnisse in ``ergebnisse``; ``ausgaben`` bringt mit, was vor der
        Schleife gerechnet ist.
        """
        ausgaben = {} if ausgaben is None else ausgaben
        paare: List[Tuple[Any, Fallausgang]] = []
        for teil in teile:
            erg = ein_teil(teil)
            if erg is None:
                continue
            if befund is not None:
                befund.ergebnisse.append(erg)
            ausgaben.update(self.ausgaben_des_teils(erg))
            paare.append((teil, erg))
        return Ausfuehrung(ausgaben, self.urteile_der_teile(p, paare), befund)

    def urteile_der_teile(self, p: Protokoll,
                          paare: Iterable[Tuple[Any, Fallausgang]]) -> List[NachweisUrteil]:
        """
        Je Teil mit seinem Ergebnis sein Urteil und die seiner weiteren
        Fragen. Teile derselben Frage (:meth:`frage_des_teils`) zieht die
        Zusammenfassung zusammen; die Herleitung sagt, welcher massgebend ist.
        Auch fuer wer die Teile selbst rechnet, statt mit :meth:`je_teil`.
        """
        urteile: List[NachweisUrteil] = []
        fragen: Dict[str, List[NachweisUrteil]] = {}
        for teil, erg in paare:
            neue = [self.urteil_des_teils(teil, erg), *erg.weitere]
            frage = self.frage_des_teils(teil)
            if frage is not None:
                neue = [replace(u, sammel=True, frage=frage) for u in neue]
                fragen.setdefault(frage, []).extend(neue)
            urteile += neue
        for gruppe in fragen.values():
            self.protokoll_massgebend(p, gruppe)
        return urteile

    def frage_des_teils(self, teil: Any) -> Optional[str]:
        """
        Welche Frage ein Teil beantwortet: Teile derselben zieht die
        Zusammenfassung auf den massgebenden zusammen. ``None``: seine eigene.
        Ohne eigene Angabe alle dieselbe, wo :attr:`TEILE_EINER_FRAGE`.
        """
        return "" if self.TEILE_EINER_FRAGE else None

    def teilname(self, teil: Any) -> str:
        """Wie ein Teil im Urteil heisst -- ohne eigene Angabe sein ``name``."""
        return teil.name

    def grad_des_teils(self, teil: Any) -> WertDef:
        """Der Erfuellungsgrad, der sein Urteil traegt."""
        return self.d_ausnutzung[self.teilname(teil)]

    def ausgaben_des_teils(self, erg: Any) -> Mapping[str, Groesse]:
        """Was ein Teil ausser seinem Grad ausgibt -- meist nichts."""
        return {}

    def urteil_des_teils(self, teil: Any, erg: Fallausgang) -> NachweisUrteil:
        """Das Urteil eines Teils: sein Grad, sein Name, Ausgang und Begruendung."""
        return self.urteil(self.grad_des_teils(teil), self.teilname(teil), erg.ausgang,
                           erg.begruendung)
