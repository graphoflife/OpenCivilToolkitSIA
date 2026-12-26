"""
opencivil/projekt/meldung.py -- was an einer Beschreibung nicht stimmt, und wo.

VERANTWORTUNG:
Der :class:`ProjektFehler` mit Grund und Ort, und wie ein Ort heisst: ein
Eintrag fuer sich, «Platte 'Decke'» (:func:`ort`, :func:`ort_von`), ein
Element darin, «Platte 'Decke', Lage 2» (:func:`element_ort` aus der
Datei, :func:`gebauter_ort` aus Python), ein Projekt einer Mappe
(:func:`projekt_ort`, :func:`im_projekt`). Dazu der Satz zu einem Feld, das
es nicht gibt (:func:`unbekanntes_feld`).

Wer nur melden will, braucht den Leser nicht. Bis 2026-12-11 stand das
alles in :mod:`~opencivil.projekt.lesen`, und wer nur einen Fehler werfen
wollte, hing am ganzen Leser.

DER ORT:
Ein :class:`Ort` ist ein Text, «Pfahl 'P', Schicht 2», der seine Stufen
behält: (Pfahl 'P', Schicht 2). Als ``str`` deutsch wie bisher; in einer
anderen Sprache je Stufe übersetzt, «Pieu «P», couche 2». Wer den Grund an
seiner Stelle braucht (:meth:`ProjektFehler.grund_bei`) oder ein Projekt
voranstellt (:func:`im_projekt`), vergleicht Stufen. Bis 2026-12-12 war
der Ort fertiger deutscher Text, und beide schnitten darin.
"""

from __future__ import annotations

import difflib
import traceback
from contextlib import contextmanager
from typing import Any, Iterable, Iterator, Mapping, Optional, Tuple

from opencivil.core.sprache import T, meldung_von, ohne_punkt
from opencivil.core.sprache.text import Satz, Verbunden


class Ort(Verbunden):
    """
    Wo etwas steht, Stufe für Stufe: «Platte 'Decke'», «Pfahl 'P', Schicht
    2». Leer, wo es das ganze Projekt betrifft.
    """

    __slots__ = ()

    def __new__(cls, *stufen: str) -> "Ort":
        return super().__new__(cls, [s for s in stufen if s], ", ")

    @property
    def stufen(self) -> Tuple[str, ...]:
        return self.teile


def ort_aus(wo: str) -> Ort:
    """
    ``wo`` als :class:`Ort`. Ein gewöhnlicher Text hat seine Stufen
    zwischen «, », wie ein Ort als Text: «Pfahl 'P', Schicht 2».
    """
    if isinstance(wo, Ort):
        return wo
    return Ort(*wo.split(", ")) if type(wo) is str else Ort(wo)


def ort_unter(wo: str, stufe: str) -> Ort:
    """Der Ort einer Stufe unter ``wo``: unter «Pfahl 'P'» «Pfahl 'P', Schicht 2»."""
    return Ort(*ort_aus(wo).stufen, stufe)


#: Wie eine Meldung Ort und Grund verbindet: «Platte 'Decke': noch keine Bewehrung.»
def gemeldet(wo: str, grund: str) -> str:
    """«{wo}: {grund}» -- ohne Ort der Grund allein."""
    return T("{wo}: {grund}", wo=wo, grund=grund) if wo else grund


class ProjektFehler(Exception):
    """
    Die Projektbeschreibung ist in sich nicht stimmig. ``grund`` sagt, was
    nicht stimmt, als Satz mit Punkt; ``wo``, wo -- wie der Eintrag in
    Meldungen heisst (:func:`ort`), «Platte 'Decke'», tiefer «Pfahl 'P',
    Schicht 2» --, leer, wo es das ganze Projekt betrifft. Die Meldung ist
    beides: «Platte 'Decke': noch keine Bewehrung.»

    Bis 2026-11-20 stand der Ort nur im Text, und wer den Grund an seiner
    Stelle brauchte, schnitt ihn wieder heraus.

    ``falsch``: die Beschreibung widerspricht sich -- ein Stahl, wo ein Beton
    hingehört, eine Platte dünner, als Überdeckung und Stäbe brauchen --,
    statt dass nur etwas fehlt. Das steht rot, was nur fehlt grau (Benutzer,
    2026-11-19). Falsch ist, wo man ändern muss, was dasteht: eine Zahl
    ausserhalb ihres Bereichs (:func:`anhalten`), zwei gleiche Namen, Stäbe
    ohne Platz. Es fehlt nur etwas, wo man ergänzt: ein Name, eine Zahl,
    eine Schicht, eine Wahl -- auch eine neue, wo es die gewählte nicht mehr
    gibt. Seit 2026-12-03 sagt es jede Regel (Benutzer: «Rot für alle
    Widersprüche»); bis dahin nur einige.

    ``form``: was gebaut war, als es nicht aufging -- ein Bild zeigt es, auch
    wo nichts rechnet, etwa zwei Anschlüsse, die sich überdecken.
    """

    def __init__(self, grund: str, *, wo: str = "", falsch: bool = False,
                 form: Any = None) -> None:
        self.wo = ort_aus(wo)
        super().__init__(gemeldet(self.wo, grund))
        self.grund = grund
        self.falsch = falsch
        self.form = form

    def grund_bei(self, wo: str) -> str:
        """
        Der Fehler, wie er an der Stelle ``wo`` steht, ohne Punkt am Ende:
        dort nur der Grund, unter ihr mit dem Rest des Orts -- «Schicht 2:
        …» bei «Pfahl 'P'» --, anderswo die ganze Meldung.
        """
        eigene, dort = self.wo.stufen, ort_aus(wo).stufen
        if eigene == dort:
            text = self.grund
        elif eigene[:len(dort)] == dort:
            text = gemeldet(Ort(*eigene[len(dort):]), self.grund)
        else:
            text = self.args[0]
        return ohne_punkt(text)


def abbruch(fehler: BaseException) -> ProjektFehler:
    """
    Eine gescheiterte Rechnung als Fehler des Bauteils, das sie anhält: der
    Rest rechnet weiter. Sagt die Ursache einen Satz -- «Der Pfahl ist nicht
    gehalten» --, ist er der Grund; sonst ist es ein Fehler des Programms,
    und der Grund sagt auch das, mit dem, was Python meldet.
    """
    if isinstance(fehler, ProjektFehler):
        return fehler
    while fehler.__cause__ is not None:
        fehler = fehler.__cause__
    grund = meldung_von(fehler)
    if not isinstance(grund, Satz):
        traceback.print_exception(fehler)
        grund = T("mit diesen Eingaben bricht die Rechnung ab, ein Fehler des Programms "
                  "({art}: {text}).", art=type(fehler).__name__, text=grund)
    return ProjektFehler(grund, falsch=True)


def falsch_wenn(grund: str, wo: str) -> Iterator[ProjektFehler]:
    """
    Was ein :class:`~opencivil.core.bereich.Bereich` abweist, an der Stelle
    ``wo`` als :class:`ProjektFehler`, falsch -- keiner, wenn ``grund`` leer
    ist: eine Zahl ausserhalb ihres Bereichs oder gegen das Feld, das sie
    begrenzt, α_min über α_max. Keine Vorgabe liegt ausserhalb ihres
    Bereichs; abgewiesen wird also nur, was jemand eingab.
    """
    if grund:
        yield ProjektFehler(grund, wo=wo, falsch=True)


def anhalten(grund: str, wo: str) -> None:
    """Haelt mit dem Fehler an, den :func:`falsch_wenn` meldet -- nichts, wenn ``grund`` leer."""
    for fehler in falsch_wenn(grund, wo):
        raise fehler


def unbekanntes_feld(wo: str, name: Any, felder: Iterable[str]) -> ProjektFehler:
    """
    Der Fehler zu einem Feld, das es nicht gibt -- mit dem ähnlichsten, das
    es gibt. Beim Lesen einer Datei und bei einer Zuweisung aus Python
    derselbe Satz.
    """
    aehnlich = difflib.get_close_matches(str(name), list(felder), n=1)
    if aehnlich:
        return ProjektFehler(T("ein Feld '{name}' gibt es nicht. Gemeint ist vielleicht "
                               "'{gemeint}'?", name=name, gemeint=aehnlich[0]), wo=wo)
    return ProjektFehler(T("ein Feld '{name}' gibt es nicht.", name=name), wo=wo)


def ort(cls: type, roh: Any) -> Ort:
    """
    Wie ein Eintrag fuer sich in Meldungen heisst: «Platte 'Decke'», ohne
    Namen mit seiner Kennung, sonst nur seine Art.
    """
    return benannter_ort(getattr(cls, "BEZEICHNUNG", cls.__name__), roh)


def benannter_ort(bezeichnung: str, roh: Any) -> Ort:
    """
    :func:`ort` mit dem Wort der Art statt ihrer Klasse: «Grundbruch 'G1'» --
    fuer einen Uebergang der Datenfassung, der die rohe Datei liest und
    keine Klasse von heute nimmt.
    """
    if not isinstance(roh, Mapping):
        return Ort(bezeichnung)
    return Ort(_benannt(bezeichnung, roh.get("name"), roh.get("kennung")) or bezeichnung)


#: Wie ein Projekt in einem Ort heisst, ohne Namen und Nummer.
PROJEKT = T("Projekt")


def projekt_ort(roh: Any, i: int) -> Ort:
    """
    Wie das Projekt an Stelle ``i`` einer Mappe in Meldungen heisst, aus der
    Datei: «Projekt 'Halle'», ohne Namen «Projekt 2». Fuer die Fehler der
    Mappe (:mod:`~opencivil.projekt.mappe`) und die Saetze eines Uebergangs
    (:mod:`~opencivil.projekt.datenfassung`).
    """
    name = roh.get("name") if isinstance(roh, Mapping) else None
    return Ort(_benannt(PROJEKT, name, None) or T("Projekt {nummer}", nummer=i + 1))


@contextmanager
def im_projekt(wer: str) -> Iterator[None]:
    """
    Ein Fehler darin nennt sein Projekt zuerst -- «Projekt 'Halle', Platte
    'Decke': …»: in einer Mappe steht eine Platte 'Decke' vielleicht in
    jedem Projekt. Wo der Ort schon das Projekt ist, steht es einmal.
    ``wer`` wie :func:`projekt_ort`.
    """
    try:
        yield
    except ProjektFehler as fehler:
        stufen, projekt = fehler.wo.stufen, ort_aus(wer).stufen
        if stufen[:1] in (projekt, (PROJEKT,)):
            stufen = stufen[1:]
        raise ProjektFehler(fehler.grund, wo=Ort(*projekt, *stufen),
                            falsch=fehler.falsch) from None


def ort_von(eintrag: Any) -> Ort:
    """
    :func:`ort` eines gelesenen Eintrags -- ein Material heisst nach seiner
    Anzeige, ohne eigenen Namen nach der Sorte.
    """
    name = getattr(eintrag, "anzeigename", None) or eintrag.name
    return ort(type(eintrag), {"name": name, "kennung": eintrag.kennung})


def element_ort(element: Any, cls: type, wo: str, feld: str, i: int) -> Ort:
    """
    Wie das Element ``i`` der Liste ``feld`` in Meldungen heisst -- aus der
    Datei, vor dem Lesen. Auch fuer ein neues, das Python anlegt
    (``MitStaeben._gelesen``): bis 2026-11-21 hiess es dort nach seiner
    Liste, «linien».
    """
    if not isinstance(element, Mapping):
        return _ort(cls, None, None, wo, feld, i)
    return _ort(cls, element.get("name"), element.get("kennung"), wo, feld, i)


def gebauter_ort(element: Any, wo: str, feld: str, i: int) -> Ort:
    """Wie ein gebautes Listenelement in Meldungen heisst -- wie :func:`element_ort` vor dem Lesen."""
    return _ort(type(element), getattr(element, "name", None),
                getattr(element, "kennung", None), wo, feld, i)


def _ort(cls: type, name: Any, kennung: Any, wo: str, feld: str, i: int) -> Ort:
    """
    Ein Bauteil oder Material heisst wie in der Oberflaeche -- «Platte 'Decke'»,
    und dort beginnt der Ort neu; alles darin mit seinem Namen, davor das
    Wort seiner Klasse (``IM_ORT``: «Geschoss 'EG'» im Erdbeben, «Kombination
    'GZT'»). Bis 2026-11-21 stand ohne Wort das Feld der Datei davor,
    «kombinationen 'GZT'»; ein Test wacht, dass jede Klasse eines hat. Nur
    Leerzeichen sind kein Name.

    Ohne Namen heisst ein Element, wie die Maske es nennt: mit dem Wort
    seiner Klasse und seiner Nummer (``IM_ORT``: «Lage 2», «Linie 3» wie in
    der Zeichnung einer Querschnittsanalyse), sonst mit seiner Kennung
    («A1», wie im Balkensystem), sonst nach Feld und Nummer. Bis 2026-11-20
    hiess es immer nach Feld und Nummer: «lagen 2», «lager 1».
    """
    bezeichnung = getattr(cls, "BEZEICHNUNG", None)
    if bezeichnung:
        return Ort(_benannt(bezeichnung, name, kennung) or _nummer(bezeichnung, i))
    im_ort = getattr(cls, "IM_ORT", None)
    if isinstance(name, str) and name.strip():
        return ort_unter(wo, T("{art} '{name}'", art=im_ort or feld, name=name))
    if im_ort:
        return ort_unter(wo, _nummer(im_ort, i))
    if isinstance(kennung, str) and kennung:
        return ort_unter(wo, kennung)
    return ort_unter(wo, _nummer(feld, i))


def _nummer(art: str, i: int) -> str:
    """«Lage 2»: das Element ``i`` einer Liste, nach seinem Wort und seiner Nummer."""
    return T("{art} {nummer}", art=art, nummer=i + 1)


def _benannt(bezeichnung: str, name: Any, kennung: Any) -> Optional[str]:
    """«Platte 'Decke'», ohne Namen «Platte q1» -- ``None`` ohne beides."""
    if isinstance(name, str) and name.strip():
        return T("{art} '{name}'", art=bezeichnung, name=name)
    if isinstance(kennung, str) and kennung:
        return T("{art} {kennung}", art=bezeichnung, kennung=kennung)
    return None
