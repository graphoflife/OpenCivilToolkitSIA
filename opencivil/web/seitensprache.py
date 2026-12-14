"""
opencivil/web/seitensprache.py -- die Sätze der Seite in jeder Sprache.

VERANTWORTUNG:
Die Seite übersetzt mit ``t('…')`` (``web/js/sprache.js``). Welche Sätze sie
so nennt, liest dieses Modul aus ihren Modulen (:func:`saetze`). Übersetzt
sind sie im Kern, in den Tafeln je Sprache (:mod:`opencivil.core.sprache`),
neben den Sätzen der Rechnung: eine Übersetzung steht an einer Stelle, und
dieselbe Prüfung nimmt sie an oder weist sie ab
(:func:`~opencivil.core.sprache.maengel`). Daraus schreibt die Brücke
(:mod:`opencivil.web.bruecke`) je Sprache ausser Deutsch die Tafel der Seite,
``web/sprachen/<sprache>.json`` (:func:`tafel`), und in ``sprache.js`` die
Liste der Sprachen (:func:`block`) -- die Seite kennt sie so, ohne den Kern
zu fragen, und ohne eine zweite Liste von Hand.

WAS DIE SEITE EINSETZT:
Nur ``{name}`` und ``{n:Last|Lasten}``; Zahlen setzt sie vorher selbst. Die
Fälle in ``tests/test_seitensprache.py`` laufen im Kern und in der Seite.

DER ZUSAMMENHANG:
Ein dritter Wert von ``t``, ``t('Feld', {}, 'maske')``, ist ein fester
Text; der Satz heisst dann «Feld|maske» (:func:`~opencivil.core.sprache.text.schluessel`).

DIE SEITE SELBST:
Was ``web/index.html`` fest enthält, übersetzt ``sprache.js`` beim Start:
ein Element mit ``data-t="text title aria-label"`` bekommt seinen Text
und die genannten Attribute in der Sprache der Seite. Im HTML steht der
deutsche Satz; ihn liest :func:`saetze_der_seite`.

DER ERSTE WERT VON t:
Ist ein fester Text: ein Literal in einfachen oder doppelten Anführungen
oder ohne ``${…}`` in Backticks, auch mehrere mit ``+`` verbunden, wie ein
langer Satz über zwei Zeilen. Steht etwas anderes da, bricht das Lesen ab:
der Satz fehlte sonst still in jeder Tafel.
"""

from __future__ import annotations

import json
import re
from html.parser import HTMLParser
from pathlib import Path
from typing import Dict, Iterator, List, Optional, Tuple

from opencivil.core.sprache import FERTIG, SPRACHEN, sprachmodul, uebersetzungen
from opencivil.core.sprache.text import schluessel

WURZEL = Path(__file__).resolve().parents[2]
JS = WURZEL / "web" / "js"
ORDNER = WURZEL / "web" / "sprachen"
SPRACHMODUL = JS / "sprache.js"
SEITE = WURZEL / "web" / "index.html"

ANFANG = "// Sprachen: geschrieben von «python3 -m opencivil.web.bruecke», nicht von Hand ändern"
ENDE = "// Ende der Sprachen"

#: Ein Aufruf von ``t`` -- nicht ``x.t(``, nicht ``set(``.
_AUFRUF = re.compile(r"(?<![\w.$])t\(")

#: Was in einem Literal hinter einem Rückstrich steht.
_FLUCHT = {"n": "\n", "t": "\t", "'": "'", '"': '"', "`": "`", "\\": "\\"}


def flucht(text: str, i: int) -> Tuple[str, int]:
    """
    Das Zeichen, für das die Flucht ab ``text[i]`` (dem Rückstrich) steht,
    und die Stelle dahinter -- ValueError, wo der Leser sie nicht kennt.
    """
    folgt = text[i + 1]
    if folgt == "u":
        return chr(int(text[i + 2:i + 6], 16)), i + 6
    if folgt not in _FLUCHT:
        raise ValueError(f"unbekannte Flucht «\\{folgt}»")
    return _FLUCHT[folgt], i + 2


def _literal(text: str, i: int) -> Tuple[str, int]:
    """Das Literal ab ``text[i]`` und die Stelle dahinter -- ValueError, wo keines steht."""
    zeichen = text[i:i + 1]
    if zeichen not in ("'", '"', "`"):
        raise ValueError("kein fester Text")
    wert, i = [], i + 1
    while text[i] != zeichen:
        if text[i] == "\\":
            gelesen, i = flucht(text, i)
            wert.append(gelesen)
            continue
        if zeichen == "`" and text.startswith("${", i):
            raise ValueError("ein Wert in Backticks")
        if zeichen != "`" and text[i] == "\n":
            raise ValueError("ein Literal über das Zeilenende")
        wert.append(text[i])
        i += 1
    return "".join(wert), i + 1


def _erster_wert(text: str, i: int) -> Tuple[str, int]:
    """
    Der erste Wert eines Aufrufs ab ``text[i]``: Literale, mit ``+``
    verbunden -- und die Stelle dahinter.
    """
    teile = []
    while True:
        while text[i].isspace():
            i += 1
        teil, i = _literal(text, i)
        teile.append(teil)
        while text[i].isspace():
            i += 1
        if text[i] != "+":
            break
        i += 1
    if text[i] not in ",)":
        raise ValueError("nach dem Text kommt weder «,» noch «)»")
    return "".join(teile), i


def _bis(text: str, i: int, komma: bool) -> int:
    """
    Die Stelle hinter einem Ausdruck ab ``text[i]``: die erste schliessende
    Klammer auf seiner Ebene, mit ``komma`` auch das erste Komma dort. Was in
    Anführungen steht, zählt nicht.
    """
    tiefe = 0
    while True:
        zeichen = text[i]
        if zeichen in "'\"`":
            i = _hinter_literal(text, i)
            continue
        if zeichen in "([{":
            tiefe += 1
        elif zeichen in ")]}":
            if tiefe == 0:
                return i
            tiefe -= 1
        elif zeichen == "," and komma and tiefe == 0:
            return i
        i += 1


def _hinter_literal(text: str, i: int) -> int:
    """Die Stelle hinter dem Literal ab ``text[i]``, auch einem mit ``${…}``."""
    zeichen, i = text[i], i + 1
    while text[i] != zeichen:
        if text[i] == "\\":
            i += 2
        elif zeichen == "`" and text.startswith("${", i):
            i = _bis(text, i + 2, komma=False) + 1
        else:
            i += 1
    return i + 1


def _zusammenhang(text: str, i: int) -> Tuple[str, int]:
    """
    Der Zusammenhang hinter dem ersten Wert ab ``text[i]``, dem Komma
    danach -- ``t('Feld', {}, 'maske')`` -- und die Stelle hinter ihm; leer
    ohne einen.
    """
    if text[i] != ",":
        return "", i
    i = _bis(text, i + 1, komma=True)
    if text[i] != ",":
        return "", i
    i += 1
    while text[i].isspace():
        i += 1
    if text[i] == ")":
        return "", i
    return _literal(text, i)


def saetze_in(text: str, wo: str = "") -> Iterator[str]:
    """Jeder Satz, den ``text`` mit ``t('…')`` nennt -- ValueError mit Ort, wo keiner fest ist."""
    for satz, _, _ in stellen_in(text, wo):
        yield satz


def stellen_in(text: str, wo: str = "") -> Iterator[Tuple[str, int, int]]:
    """
    Wie :func:`saetze_in`, je Satz mit der Stelle seines ersten Literals und
    der hinter seinem letzten -- für die Sperrklinke der Sprachen, die zählt,
    was ausserhalb von ``t`` steht (``werkzeug/sprachquellen.py``).
    """
    for treffer in _AUFRUF.finditer(text):
        zeile = text.count("\n", 0, treffer.start()) + 1
        try:
            satz, ende = _erster_wert(text, treffer.end())
            zusammenhang, _ = _zusammenhang(text, ende)
        except (ValueError, IndexError) as fehler:
            raise ValueError(f"{wo}:{zeile}: t() braucht als ersten Wert einen festen Text "
                             f"({fehler}).") from None
        try:
            satz = schluessel(satz, zusammenhang)
        except ValueError as fehler:
            raise ValueError(f"{wo}:{zeile}: {fehler}") from None
        yield satz, treffer.end(), ende


class Markiert(HTMLParser):
    """
    Was ein HTML mit ``data-t`` zum Übersetzen markiert: je Satz seine Zeile
    (:attr:`saetze`) -- der Text eines Elements, wo ``data-t`` «text» nennt,
    und jedes Attribut, das es nennt. Ein Element mit Text darin darf keine
    Kinder haben: ``sprache.js`` ersetzt seinen ganzen Text.
    """

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.saetze: List[Tuple[int, str]] = []
        self._text: Optional[List[str]] = None
        self._zeile = 0

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        if self._text is not None:
            raise ValueError(f"web/index.html:{self.getpos()[0]}: <{tag}> in einem Element "
                             "mit data-t=\"text\" -- sein Text wird ganz ersetzt.")
        werte = dict(attrs)
        was = (werte.get("data-t") or "").split()
        for name in was:
            if name != "text":
                if not werte.get(name):
                    raise ValueError(f"web/index.html:{self.getpos()[0]}: data-t nennt «{name}», "
                                     "das Element hat es nicht.")
                self.saetze.append((self.getpos()[0], werte[name]))
        if "text" in was:
            self._text, self._zeile = [], self.getpos()[0]

    def handle_data(self, data: str) -> None:
        if self._text is not None:
            self._text.append(data)

    def handle_endtag(self, tag: str) -> None:
        if self._text is not None:
            satz = "".join(self._text).strip()
            if not satz:
                raise ValueError(f"web/index.html:{self._zeile}: data-t nennt «text», "
                                 "das Element hat keinen.")
            self.saetze.append((self._zeile, satz))
            self._text = None


def saetze_der_seite(text: str) -> List[Tuple[int, str]]:
    """Je Satz, den ``web/index.html`` mit ``data-t`` markiert, seine Zeile und er selbst."""
    leser = Markiert()
    leser.feed(text)
    leser.close()
    return leser.saetze


def saetze() -> List[str]:
    """Die Sätze der Seite, die ``t`` oder ``data-t`` nennt, jeder einmal, sortiert."""
    gefunden = set()
    for datei in sorted(JS.glob("*.js")):
        if datei != SPRACHMODUL:
            gefunden.update(saetze_in(datei.read_text(encoding="utf-8"),
                                      datei.relative_to(WURZEL).as_posix()))
    gefunden.update(satz for _, satz in saetze_der_seite(SEITE.read_text(encoding="utf-8")))
    return sorted(gefunden)


def tafel(sprache: str) -> Dict[str, object]:
    """
    Die Tafel der Seite in ``sprache``: die Regel ihrer Einzahl und je Satz
    der Seite seine Übersetzung, wo sie die Prüfung des Kerns besteht.
    """
    uebersetzt = uebersetzungen(sprache)
    return {"einzahl": sprachmodul(sprache).EINZAHL,
            "saetze": {s: uebersetzt[s] for s in saetze() if s in uebersetzt}}


def dateien() -> List[Path]:
    """Je Sprache ausser Deutsch die Datei ihrer Tafel -- Deutsch braucht keine."""
    return [ORDNER / f"{s}.json" for s in SPRACHEN if s != "de"]


def tafeln() -> Dict[Path, str]:
    """Je Sprache ausser Deutsch ihre Datei und deren Inhalt."""
    return {pfad: json.dumps(tafel(pfad.stem), ensure_ascii=False, indent=1) + "\n"
            for pfad in dateien()}


def block() -> str:
    """Was in ``sprache.js`` zwischen :data:`ANFANG` und :data:`ENDE` steht."""
    return (f"export const SPRACHEN = {json.dumps(SPRACHEN, ensure_ascii=False)};\n"
            f"export const FERTIG = {json.dumps(list(FERTIG))};\n")
