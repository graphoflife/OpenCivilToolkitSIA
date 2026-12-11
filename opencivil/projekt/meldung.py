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
"""

from __future__ import annotations

import difflib
from contextlib import contextmanager
from typing import Any, Iterable, Iterator, Mapping, Optional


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
    """

    def __init__(self, grund: str, *, wo: str = "", falsch: bool = False) -> None:
        super().__init__(f"{wo}: {grund}" if wo else grund)
        self.grund = grund
        self.wo = wo
        self.falsch = falsch

    def grund_bei(self, wo: str) -> str:
        """
        Der Fehler, wie er an der Stelle ``wo`` steht, ohne Punkt am Ende:
        dort nur der Grund, unter ihr mit dem Rest des Orts -- «Schicht 2:
        …» bei «Pfahl 'P'» --, anderswo die ganze Meldung.
        """
        if self.wo == wo:
            text = self.grund
        elif self.wo.startswith(f"{wo}, "):
            text = f"{self.wo[len(wo) + 2:]}: {self.grund}"
        else:
            text = str(self)
        return text.removesuffix(".")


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
    return ProjektFehler(f"ein Feld '{name}' gibt es nicht."
                         + (f" Gemeint ist vielleicht '{aehnlich[0]}'?" if aehnlich else ""), wo=wo)


def ort(cls: type, roh: Any) -> str:
    """
    Wie ein Eintrag fuer sich in Meldungen heisst: «Platte 'Decke'», ohne
    Namen mit seiner Kennung, sonst nur seine Art.
    """
    bezeichnung = getattr(cls, "BEZEICHNUNG", cls.__name__)
    if not isinstance(roh, Mapping):
        return bezeichnung
    return _benannt(bezeichnung, roh.get("name"), roh.get("kennung")) or bezeichnung


def projekt_ort(roh: Any, i: int) -> str:
    """
    Wie das Projekt an Stelle ``i`` einer Mappe in Meldungen heisst, aus der
    Datei: «Projekt 'Halle'», ohne Namen «Projekt 2». Fuer die Fehler der
    Mappe (:mod:`~opencivil.projekt.mappe`) und die Saetze eines Uebergangs
    (:mod:`~opencivil.projekt.datenfassung`).
    """
    name = roh.get("name") if isinstance(roh, Mapping) else None
    return _benannt("Projekt", name, None) or f"Projekt {i + 1}"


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
        wo = fehler.wo
        for eigen in (wer, "Projekt"):
            if wo == eigen or wo.startswith(f"{eigen}, "):
                raise ProjektFehler(fehler.grund, wo=wer + wo[len(eigen):],
                                    falsch=fehler.falsch) from None
        raise ProjektFehler(fehler.grund, wo=f"{wer}, {wo}" if wo else wer,
                            falsch=fehler.falsch) from None


def ort_von(eintrag: Any) -> str:
    """
    :func:`ort` eines gelesenen Eintrags -- ein Material heisst nach seiner
    Anzeige, ohne eigenen Namen nach der Sorte.
    """
    name = getattr(eintrag, "anzeigename", None) or eintrag.name
    return ort(type(eintrag), {"name": name, "kennung": eintrag.kennung})


def element_ort(element: Any, cls: type, wo: str, feld: str, i: int) -> str:
    """
    Wie das Element ``i`` der Liste ``feld`` in Meldungen heisst -- aus der
    Datei, vor dem Lesen. Auch fuer ein neues, das Python anlegt
    (``MitStaeben._gelesen``): bis 2026-11-21 hiess es dort nach seiner
    Liste, «linien».
    """
    if not isinstance(element, Mapping):
        return _ort(cls, None, None, wo, feld, i)
    return _ort(cls, element.get("name"), element.get("kennung"), wo, feld, i)


def gebauter_ort(element: Any, wo: str, feld: str, i: int) -> str:
    """Wie ein gebautes Listenelement in Meldungen heisst -- wie :func:`element_ort` vor dem Lesen."""
    return _ort(type(element), getattr(element, "name", None),
                getattr(element, "kennung", None), wo, feld, i)


def _ort(cls: type, name: Any, kennung: Any, wo: str, feld: str, i: int) -> str:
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
        return _benannt(bezeichnung, name, kennung) or f"{bezeichnung} {i + 1}"
    im_ort = getattr(cls, "IM_ORT", None)
    if isinstance(name, str) and name.strip():
        return f"{wo}, {im_ort or feld} '{name}'"
    if im_ort:
        return f"{wo}, {im_ort} {i + 1}"
    if isinstance(kennung, str) and kennung:
        return f"{wo}, {kennung}"
    return f"{wo}, {feld} {i + 1}"


def _benannt(bezeichnung: str, name: Any, kennung: Any) -> Optional[str]:
    """«Platte 'Decke'», ohne Namen «Platte q1» -- ``None`` ohne beides."""
    if isinstance(name, str) and name.strip():
        return f"{bezeichnung} '{name}'"
    if isinstance(kennung, str) and kennung:
        return f"{bezeichnung} {kennung}"
    return None
