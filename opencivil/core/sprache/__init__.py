"""
opencivil/core/sprache -- in welchen Sprachen das Werkzeug spricht, und wie
es Wörter in einen Satz setzt.

VERANTWORTUNG:
Das Werkzeug spricht Deutsch, Englisch, Französisch und Italienisch
(:data:`SPRACHEN`); massgebend ist die deutsche Fassung. Im Kern ist jeder
Satz deutsch. Was übersetzt werden soll, ist ein
:class:`~opencivil.core.sprache.text.T`: ein deutscher Satz, der seine
Vorlage und seine Werte kennt -- oder ein anderer
:class:`~opencivil.core.sprache.text.Satz`. Übersetzt wird erst am Ausgang, mit
:func:`~opencivil.core.sprache.text.auf` -- an die Seite, in den Bericht,
an Claude (Benutzer, 2026-12-04).

Dazu die Hilfen, mit denen ein Satz Wörter aufnimmt: «A, B und C»
(:func:`~opencivil.core.sprache.text.aufgezaehlt`; bis 2026-11-27 stand
dieselbe Zeile an fünf Stellen), der grosse Anfang
(:func:`~opencivil.core.sprache.text.satzanfang`) und die Fachbegriffe des
Lexikons mit ihrem Artikel, «einen Beton», «de l’armature»
(:class:`~opencivil.core.sprache.lexikon.Begriff`).

Je Sprache ein Modul (``de.py``) oder Paket (``en/``, ``fr/``, ``it/``): die
Regel der Einzahl, ihre Wörter aus einem Buchstaben, die Wörter des Lexikons
und die übersetzten Sätze, diese je Gebiet in einem Teil
(:mod:`opencivil.core.sprache.teile`). Geladen wird es erst, wenn ein Satz in
diese Sprache soll.

FERTIG:
Die Seite bietet eine Sprache erst an, wenn sie fertig ist (:data:`FERTIG`):
jeder Satz übersetzt, nichts mehr zu prüfen. Vorher nur, wer
``?sprachen=alle`` an die Adresse hängt -- so lässt sich jeder Stand
freigeben, auch mitten in der Arbeit an den Sprachen (Benutzer, 2026-12-12).
"""

from __future__ import annotations

from contextvars import ContextVar

from opencivil.core.sprache.lexikon import Begriff, Begriffe
from opencivil.core.sprache.normstelle import Normstelle, normstelle
from opencivil.core.sprache.text import (
    PRUEFSPRACHE, SPRACHEN, Gemischt, Satz, T, auf, aufgezaehlt, beschriftung, eingesetzt, gueltig,
    ist_zeichen,
    maengel, meldung_von, ohne_punkt, satzanfang, sprachmodul, uebersetzungen, verbunden)

#: Die Sprachen, die fertig sind: alle vier seit dem 2026-12-17 – auf Wunsch
#: des Benutzers vor dem Gegenlesen durch eine Fachperson; was dafür ansteht,
#: steht in TODO.
FERTIG = ("de", "en", "fr", "it")

#: Je Faden und je Aufgabe eigen: setzte ein Faden des Servers sie, sähe ein
#: anderer, der gleichzeitig rechnet, nicht seine Sprache (bis 2026-12-17 eine
#: Variable des Moduls).
_vorgabe: ContextVar[str] = ContextVar("sprache_vorgabe", default="de")


def vorgabe() -> str:
    """
    Die Sprache einer Ausgabe, die keine nennt (:mod:`opencivil.ergebnis`):
    Deutsch, in der App «Python» die der Seite -- ihr Faden setzt sie mit
    jeder Anfrage (:func:`opencivil.konsole.dienst.bearbeite_json`).
    """
    return _vorgabe.get()


def vorgabe_setzen(sprache: str) -> None:
    """Setzt die Sprache einer Ausgabe, die keine nennt (:func:`vorgabe`), im laufenden Faden."""
    _vorgabe.set(gueltig(sprache))


__all__ = ["Begriff", "Begriffe", "FERTIG", "Gemischt", "Normstelle", "PRUEFSPRACHE", "SPRACHEN",
           "Satz", "T", "auf", "aufgezaehlt", "beschriftung", "eingesetzt", "gueltig", "ist_zeichen", "maengel",
           "meldung_von", "normstelle", "ohne_punkt",
           "satzanfang", "sprachmodul", "uebersetzungen", "verbunden", "vorgabe",
           "vorgabe_setzen"]
