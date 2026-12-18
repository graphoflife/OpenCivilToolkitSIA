"""
werkzeug/sprachquellen.py -- wo die Sätze des Werkzeugs stehen, für die
Werkzeuge und Tests der Sprachen.

VERANTWORTUNG:
Was die Übersetzung braucht, aber nicht rechnet, und darum nicht ins Paket
gehört:

- **Die Vorlagen** (:func:`vorlagen`): jeder feste Text, den der Kern mit
  ``T("…")`` setzt, gelesen über ``ast``, und jeder, den die Seite mit
  ``t('…')`` nennt (:mod:`opencivil.web.seitensprache`). Nur zu ihnen gibt es
  eine Übersetzung; eine zu einer Vorlage, die es nicht mehr gibt, ist
  verwaist (:func:`verwaist`). Ein ``T`` ohne festen Text nennt
  :func:`nicht_fest`: seine Vorlage wäre jedes Mal eine andere.
- **Die deutschen Texte ausserhalb einer Vorlage** (:func:`ausserhalb`), je
  Modul gezählt -- im Kern über ``ast``, in der Seite über die Literale ihrer
  Module. Die Zahl darf nur sinken (``tests/test_sprachen.py``, die
  Sperrklinke); sie zeigt, wo die Arbeit der Schritte 7 und 8 liegt.
- **Die Tafeln der Sprachen bearbeiten** (:func:`eintragen`,
  :func:`schluessel_ersetzen`, :func:`zu_pruefen_setzen`): eine Übersetzung
  kommt in den Teil ihres Gebiets (:func:`gebiet`, :mod:`opencivil.core.sprache.teile`);
  ``werkzeug/sprache_eintragen.py`` trägt ganze Stapel ein,
  ``werkzeug/sprache_nachziehen.py`` zieht eine Übersetzung mit, wenn sich
  ihr deutscher Satz ändert.
- **Ob eine Sprache fertig ist** (:func:`bereit`): erst dann gehört sie in
  ``FERTIG`` (:mod:`opencivil.core.sprache`).

WAS DEUTSCH IST:
Ein Text mit einem Leerzeichen und einem Wort mit grossem Anfang oder einem
Umlaut, oder ein einzelnes Wort mit grossem Anfang oder Umlaut
(:func:`deutsch`) -- grob, aber gleich bei jedem Lauf. «Keine Einwirkung →
kein Nachweis.» zählt, «Verschiebung» und «häufig» auch, «ist-an knopf»
nicht, «f_cd = 16.7» nicht, «Kap. 9.2.8» nicht, «mitte» und «Python» nicht.
Nicht gezählt wird, was ein Schlüssel ist: ein Schlüssel eines ``dict``, was
in eckigen Klammern oder in einem Vergleich steht; in der Seite auch, was ein
``Error``, ``console`` oder ``performance`` bekommt -- das liest niemand in
der Oberfläche. ``web/index.html`` zählt mit, ausser in ``<template>``,
``<script>`` und ``<style>``.
"""

from __future__ import annotations

import ast
import functools
import json
import re
import sys
import textwrap
from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path
from typing import Dict, FrozenSet, Iterator, List, Optional, Set, Tuple

WURZEL = Path(__file__).resolve().parents[1]
if str(WURZEL) not in sys.path:
    sys.path.insert(0, str(WURZEL))

from opencivil.core.sprache import SPRACHEN, maengel, sprachmodul  # noqa: E402
from opencivil.core.sprache.normstelle import BLEIBT, unbekannte_woerter  # noqa: E402
from opencivil.core.sprache.text import schluessel  # noqa: E402
from opencivil.web import seitensprache  # noqa: E402

KERN = WURZEL / "opencivil"
TAFELN = KERN / "core" / "sprache"
JS = WURZEL / "web" / "js"
SEITE = WURZEL / "web" / "index.html"

#: Die Sprachen mit Übersetzungen -- je ein Paket unter :data:`TAFELN`.
UEBERSETZT = tuple(s for s in SPRACHEN if s != "de")

#: Wie lang eine Zeile im Code sein darf.
BREITE = 100


# ===========================================================================
# Was deutsch ist
# ===========================================================================

_GROSS = re.compile(r"(?<![\w\\])[A-ZÄÖÜ][a-zäöüß]{3,}")
#: Ein Umlaut in einem Wort von zwei Buchstaben an -- ein einzelner ist ein
#: Formelzeichen, «ü = 150 mm ≥ ü_min» (bis 2026-12-17 zählte er als deutsch).
_UMLAUT = re.compile(r"(?<![^\W\d_])(?=[A-Za-zäöüßÄÖÜ]{2})[A-Za-z]*[äöüßÄÖÜ]")


#: Ein einzelnes deutsches Wort: ein Nomen von vier Buchstaben an oder ein Wort mit Umlaut.
_WORT = re.compile(r"[A-ZÄÖÜ][a-zäöüß]{3,}|(?=[a-zäöüß]{2})[a-zäöüß]*[äöüß][a-zäöüß]*")

#: Einzelne Wörter, die in jeder Sprache so heissen: Namen -- «Open» ist der
#: Anfang von «OpenCivilToolkitSIA», wo die Seite ihn eigens setzt.
NAMEN = frozenset({
    "Chrome", "Claude", "Firefox", "Linux", "Markdown", "Obsidian", "Open", "Pyodide", "Python",
    "Safari", "Windows"})


def deutsch(text: str) -> bool:
    """
    Ob ``text`` deutscher Text ist: ein Leerzeichen, dazu ein Nomen von vier
    Buchstaben an oder ein Umlaut -- oder ein einzelnes solches Wort, ausser
    einem Namen (:data:`NAMEN`). «Kap. 9.2.8» ist eine Fundstelle. Ein
    weiches Trennzeichen (``\\u00AD``) zählt nicht.
    """
    text = text.replace("\u00ad", "").strip()
    if any(z.isspace() for z in text):
        return bool(_GROSS.search(text) or _UMLAUT.search(text))
    return bool(_WORT.fullmatch(text)) and text not in NAMEN


# ===========================================================================
# Wie eine Übersetzung geschrieben ist
# ===========================================================================

#: Das schmale feste Leerzeichen -- im Französischen vor «:», «;», «!», «?»
#: und innen an den Guillemets.
SCHMAL = "\u202f"

#: Die Schrift je Sprache: wie ein Zitat steht und was nie vorkommt. «--»
#: ist nirgends ein Gedankenstrich (Benutzer, 2026-11-19), der Apostroph ist
#: ’ (Plan vom 2026-12-12).
SCHRIFT = {
    "de": {"zitat": "«…»", "nie": ("--",)},
    "en": {"zitat": "“…”", "nie": ("--", "«", "»", '"', "'")},
    "fr": {"zitat": f"«{SCHMAL}…{SCHMAL}»", "nie": ("--", "“", "”", '"', "'")},
    "it": {"zitat": "«…»", "nie": ("--", "“", "”", '"', "'")},
}

#: Redewendungen, in denen ein Wort des Lexikons nicht der Begriff ist.
REDEWENDUNGEN = re.compile(r"\b(?:for example|par exemple|ad esempio|per esempio)\b", re.I)

#: Felder und Begriffe einer Vorlage -- sie sind keine Schrift. Dazu der
#: Strich eines Formelzeichens, «c'_k», «φ'_k», «γ'», «c'»: er ist kein
#: Apostroph -- ein Buchstabe allein davor und kein Buchstabe danach.
_FELD = re.compile(r"\{[^{}]*\}|\[[^\[\]{}:]+:[^\[\]{}:]+\]|(?<=\w)'(?=_)|(?<=[α-ωΑ-Ω])'"
                   r"|(?<=\b[A-Za-z])'(?![A-Za-zÀ-ÿ])")


def schrift_falsch(text: str, sprache: str) -> List[str]:
    """Was an der Schrift von ``text`` in ``sprache`` nicht stimmt, je ein Satz."""
    text = _FELD.sub("", text)
    falsch = [f"«{zeichen}»" for zeichen in SCHRIFT[sprache]["nie"] if zeichen in text]
    if sprache == "fr":
        for i, zeichen in enumerate(text):
            # In LaTeX ist «\,» das schmale Leerzeichen.
            if zeichen in ":;!?" and i and text[i - 1] != SCHMAL and text[i - 2:i] != "\\," \
                    and not (zeichen == ":" and text[i - 1:i].isdigit()):
                falsch.append(f"vor «{zeichen}» kein schmales Leerzeichen")
            if zeichen == "«" and text[i + 1:i + 2] != SCHMAL:
                falsch.append("nach «««» kein schmales Leerzeichen")
            if zeichen == "»" and text[i - 1:i] != SCHMAL:
                falsch.append("vor «»» kein schmales Leerzeichen")
    return falsch


@functools.lru_cache(maxsize=None)
def _woerter_als_muster(sprache: str) -> "re.Pattern[str]":
    """Jedes Wort des Lexikons in ``sprache``, Einzahl und Mehrzahl, in einem Muster."""
    from opencivil.core.sprache.lexikon import woerter
    alle = {w.lower() for wort in woerter(sprache).values() for w in (wort.einzahl, wort.mehrzahl)
            if w}
    folge = "|".join(re.escape(w) for w in sorted(alle, key=len, reverse=True))
    return re.compile(rf"(?<![\w’'])(?:{folge})(?!\w)")


def begriffe_als_wort(vorlage: str, sprache: str) -> List[str]:
    """
    Die Fachbegriffe, die eine Übersetzung als Wort nennt statt über das
    Lexikon (``[Bewehrung:du]``) -- ausser in einer Redewendung.
    """
    text = REDEWENDUNGEN.sub("", _FELD.sub("", vorlage)).lower()
    return sorted(set(_woerter_als_muster(sprache).findall(text)))


def pruefen(sprache: str, deutsch: str, uebersetzt: str) -> List[str]:
    """
    Was gegen die Übersetzung ``uebersetzt`` der Vorlage ``deutsch`` spricht,
    je ein Satz -- leer, wenn sie in die Tafel darf: eine Vorlage des
    Werkzeugs, dieselben Felder, Formen der Sprache, ihre Schrift, jeder
    Fachbegriff über das Lexikon.
    """
    from opencivil.core.sprache.text import _geprueft
    if deutsch not in vorlagen():
        return ["keine Vorlage des Werkzeugs"]
    _, falsch = _geprueft(deutsch, uebersetzt, sprache)
    gruende = [falsch] if falsch else []
    gruende += schrift_falsch(uebersetzt, sprache)
    gruende += [f"«{w}» als Wort statt über das Lexikon"
                for w in begriffe_als_wort(uebersetzt, sprache)]
    return gruende


# ===========================================================================
# Die Vorlagen
# ===========================================================================


@dataclass(frozen=True)
class Ort:
    """Wo etwas im Code steht: die Datei, relativ zum Repo, und die Zeile."""

    datei: str
    zeile: int

    def __str__(self) -> str:
        return f"{self.datei}:{self.zeile}"


def ist_tafel(pfad: Path) -> bool:
    """Ob ``pfad`` zu den Tafeln der Sprachen gehört: Übersetzungen und Wörter, keine Sätze."""
    return pfad == TAFELN / "de.py" or any(pfad.is_relative_to(TAFELN / s) for s in UEBERSETZT)


def kerndateien() -> List[Path]:
    """Die Module des Kerns ausser den Tafeln der Sprachen."""
    return [p for p in sorted(KERN.rglob("*.py"))
            if not ist_tafel(p) and "__pycache__" not in p.parts]


def _relativ(pfad: Path) -> str:
    """Der Pfad relativ zum Repo -- ausserhalb, etwa in einem Test, wie er ist."""
    return pfad.relative_to(WURZEL).as_posix() if pfad.is_relative_to(WURZEL) else str(pfad)


def _baum(pfad: Path) -> ast.Module:
    return ast.parse(pfad.read_text(encoding="utf-8"), filename=str(pfad))


def _ist_t(knoten: ast.AST) -> bool:
    """Ob ``knoten`` ein Aufruf von ``T`` ist -- ``T(…)`` oder ``sprache.T(…)``."""
    if not isinstance(knoten, ast.Call):
        return False
    f = knoten.func
    return (isinstance(f, ast.Name) and f.id == "T") or (
        isinstance(f, ast.Attribute) and f.attr == "T")


def _fest(knoten: ast.Call) -> Optional[str]:
    """
    Der Schlüssel eines Aufrufs von ``T``: sein erster Wert, mit einem
    Zusammenhang «Feld|maske» -- ``None``, wo einer davon kein fester Text ist.
    """
    werte = [*knoten.args[:1], *(k.value for k in knoten.keywords if k.arg == "zusammenhang")]
    if not knoten.args or not all(isinstance(w, ast.Constant) and isinstance(w.value, str)
                                  for w in werte):
        return None
    return schluessel(*(w.value for w in werte))


def _aufrufe_von_t(pfad: Path) -> Iterator[Tuple[ast.Call, Ort]]:
    for knoten in ast.walk(_baum(pfad)):
        if _ist_t(knoten):
            yield knoten, Ort(_relativ(pfad), knoten.lineno)


def vorlagen_im_kern() -> Dict[str, List[Ort]]:
    """Jede Vorlage, die der Kern mit ``T("…")`` setzt, mit den Orten, an denen sie steht."""
    gefunden: Dict[str, List[Ort]] = {}
    for pfad in kerndateien():
        for aufruf, ort in _aufrufe_von_t(pfad):
            text = _fest(aufruf)
            if text is not None:
                gefunden.setdefault(text, []).append(ort)
    return gefunden


def nicht_fest() -> List[Ort]:
    """Wo ``T`` keinen festen Text bekommt: ``T(f"…")``, ``T(name)`` -- je ein Fehler."""
    return [ort for pfad in kerndateien() for aufruf, ort in _aufrufe_von_t(pfad)
            if _fest(aufruf) is None]


def vorlagen_der_seite() -> Dict[str, List[Ort]]:
    """Jeder Satz, den die Seite mit ``t('…')`` nennt, mit den Orten, an denen er steht."""
    gefunden: Dict[str, List[Ort]] = {}
    for pfad in seitendateien():
        text = pfad.read_text(encoding="utf-8")
        for satz, anfang, _ in seitensprache.stellen_in(text, _relativ(pfad)):
            gefunden.setdefault(satz, []).append(
                Ort(_relativ(pfad), text.count("\n", 0, anfang) + 1))
    for zeile, satz in seitensprache.saetze_der_seite(SEITE.read_text(encoding="utf-8")):
        gefunden.setdefault(satz, []).append(Ort(_relativ(SEITE), zeile))
    return gefunden


@functools.lru_cache(maxsize=None)
def orte() -> Dict[str, Tuple[Ort, ...]]:
    """Jede Vorlage des Werkzeugs, im Kern und in der Seite, mit ihren Orten -- einmal je Lauf."""
    alle: Dict[str, List[Ort]] = {}
    for gefunden in (vorlagen_im_kern(), vorlagen_der_seite()):
        for vorlage, wo in gefunden.items():
            alle.setdefault(vorlage, []).extend(wo)
    return {vorlage: tuple(sorted(wo, key=str)) for vorlage, wo in alle.items()}


def vorlagen() -> FrozenSet[str]:
    """Jede Vorlage des Werkzeugs: die des Kerns und die Sätze der Seite."""
    return frozenset(orte())


def gebiet(ort: Ort) -> str:
    """
    In welchen Teil der Tafeln ein Satz von ``ort`` gehört: im Kern sein
    Paket («projekt», «nachweis»; ein Modul direkt unter ``opencivil/``
    «allgemein»), in der Seite ``seite_`` und der Anfang des Moduls bis zum
    ersten «_» («seite_bs» für ``bs_texte.js``) -- so stehen die Sätze einer
    App beieinander.
    """
    pfad = Path(ort.datei)
    if pfad.suffix in (".js", ".html"):
        return "seite_" + pfad.stem.split("_")[0]
    teile = pfad.relative_to("opencivil").parts
    return teile[0] if len(teile) > 1 else "allgemein"


def gebiet_von(vorlage: str) -> Optional[str]:
    """Das Gebiet einer Vorlage: das ihres ersten Orts -- ``None``, wo es sie nicht gibt."""
    wo = orte().get(vorlage)
    return gebiet(wo[0]) if wo else None


def verwaist(sprache: str) -> List[str]:
    """Die Übersetzungen in ``sprache``, deren deutsche Vorlage es nicht mehr gibt."""
    bekannt = vorlagen()
    return sorted(s for s in sprachmodul(sprache).SAETZE if s not in bekannt)


def fehlend(sprache: str) -> List[str]:
    """Die Vorlagen ohne Übersetzung in ``sprache``, die die Prüfung besteht."""
    from opencivil.core.sprache import uebersetzungen
    da = uebersetzungen(sprache)
    return sorted(v for v in vorlagen() if v not in da)


def bereit(sprache: str) -> List[str]:
    """
    Warum ``sprache`` noch nicht in ``FERTIG`` gehört, je ein Satz -- leer,
    wenn sie es darf: jede Vorlage übersetzt, keine Übersetzung falsch oder
    noch zu prüfen. Die Sprachprobe (``tests/test_sprachprobe.py``) prüft
    dazu, dass am Ausgang nichts deutsch bleibt.
    """
    if sprache == "de":
        return []
    gruende = []
    ohne, falsch = fehlend(sprache), maengel(sprache)
    if ohne:
        gruende.append(f"{len(ohne)} Vorlagen ohne Übersetzung")
    if falsch:
        gruende.append(f"{len(falsch)} Übersetzungen passen nicht")
    if sprachmodul(sprache).ZU_PRUEFEN:
        gruende.append(f"{len(sprachmodul(sprache).ZU_PRUEFEN)} Übersetzungen noch zu prüfen")
    return gruende


# ===========================================================================
# Deutsch ausserhalb einer Vorlage: die Sperrklinke
# ===========================================================================


def _docstrings(alle: List[ast.AST]) -> Set[int]:
    """
    Die Texte, die als Anweisung allein stehen: Docstrings, auch die eines
    Feldes unter ihm -- sie erklären, niemand liest sie in der Oberfläche.
    """
    return {id(k.value) for k in alle if isinstance(k, ast.Expr)
            and isinstance(k.value, ast.Constant) and isinstance(k.value.value, str)}


#: Aufrufe, deren ``name=`` ein Schlüssel ist: der Name einer Formel im
#: Notizbuch oder eines Zwischenwerts -- er bleibt deutsch.
NAME_IST_SCHLUESSEL = frozenset({"formel", "ansatz", "Formel", "geteilt",
                                 "protokoll_abminderung", "protokoll_traegheit"})


def _aufgerufen(aufruf: ast.Call) -> str:
    """Der Name der aufgerufenen Funktion oder Methode."""
    f = aufruf.func
    return f.attr if isinstance(f, ast.Attribute) else getattr(f, "id", "")


def _ausgenommen(alle: List[ast.AST]) -> Set[int]:
    """
    Was nicht zählt: Docstrings, die Vorlage eines ``T``, ein Schlüssel:
    eines ``dict``, in eckigen Klammern, in einem Vergleich, der Name einer
    Formel (:data:`NAME_IST_SCHLUESSEL`) -- und Namen des Codes: eine
    Typangabe in Anführungszeichen, ``__all__``.
    """
    ids = _docstrings(alle)
    for knoten in alle:
        typen = [getattr(knoten, "annotation", None), getattr(knoten, "returns", None)]
        for typ in typen:
            if typ is not None:
                ids.update(id(k) for k in ast.walk(typ))
        if isinstance(knoten, ast.Assign) and any(
                isinstance(z, ast.Name) and z.id == "__all__" for z in knoten.targets):
            ids.update(id(k) for k in ast.walk(knoten.value))
        if _ist_t(knoten) and knoten.args:
            ids.add(id(knoten.args[0]))
        if isinstance(knoten, ast.Call) and _aufgerufen(knoten) in NAME_IST_SCHLUESSEL:
            for kw in knoten.keywords:
                if kw.arg == "name":
                    ids.update(id(k) for k in ast.walk(kw.value))
        if isinstance(knoten, ast.Dict):
            ids.update(id(k) for k in knoten.keys if k is not None)
        if isinstance(knoten, ast.Subscript):
            ids.add(id(knoten.slice))
        if isinstance(knoten, ast.Compare):
            ids.update(id(k) for k in (knoten.left, *knoten.comparators))
    return ids


def _texte_python(pfad: Path) -> Iterator[Tuple[int, str]]:
    """Je Text eines Moduls die Zeile und der Text; ein f-String ist einer, seine festen Teile."""
    alle = list(ast.walk(_baum(pfad)))
    aus = _ausgenommen(alle)
    innen: Set[int] = set()
    for knoten in alle:
        if isinstance(knoten, ast.JoinedStr):
            innen.update(id(k) for k in ast.walk(knoten) if k is not knoten)
            if id(knoten) not in aus:
                yield knoten.lineno, "".join(
                    k.value for k in knoten.values
                    if isinstance(k, ast.Constant) and isinstance(k.value, str))
    for knoten in alle:
        if isinstance(knoten, ast.Constant) and isinstance(knoten.value, str) \
                and id(knoten) not in aus and id(knoten) not in innen:
            yield knoten.lineno, knoten.value


# Die Literale eines Moduls der Seite: ein einfacher Leser, der Kommentare,
# Zeichenketten, Backticks mit ${…} und reguläre Ausdrücke kennt.

#: Wonach ein «/» einen regulären Ausdruck beginnt, keine Division.
_VOR_REGEX = set("(,=:[!&|?{};+-*%<>~^")


def _flucht(text: str, i: int, wert: List[str]) -> int:
    """Hängt das Zeichen der Flucht ab ``text[i]`` an ``wert``; gibt die Stelle dahinter."""
    try:
        zeichen, i = seitensprache.flucht(text, i)
    except (ValueError, IndexError):
        zeichen, i = text[i + 1:i + 2], i + 2
    wert.append(zeichen)
    return i


def _literale_js(text: str) -> Iterator[Tuple[int, int, str]]:
    """Je Literal seine Stelle, die dahinter und sein fester Text -- in Backticks ohne ${…}."""
    i, n = 0, len(text)
    letztes = ""
    stapel: List[int] = []          # je offenes ${ die Tiefe seiner Klammern
    while i < n:
        z = text[i]
        if text.startswith("//", i):
            i = text.find("\n", i)
            i = n if i < 0 else i
            continue
        if text.startswith("/*", i):
            i = text.find("*/", i + 2)
            i = n if i < 0 else i + 2
            continue
        if z in "'\"":
            anfang, i, wert = i, i + 1, []
            while i < n and text[i] != z:
                if text[i] == "\\":
                    i = _flucht(text, i, wert)
                    continue
                wert.append(text[i])
                i += 1
            i += 1
            letztes = z
            yield anfang, i, "".join(wert)
            continue
        if z == "`" or (z == "}" and stapel and stapel[-1] == 0):
            if z == "}":
                stapel.pop()
            anfang, i, wert = i, i + 1, []
            while i < n and text[i] != "`":
                if text[i] == "\\":
                    i = _flucht(text, i, wert)
                    continue
                if text.startswith("${", i):
                    stapel.append(0)
                    i += 2
                    break
                wert.append(text[i])
                i += 1
            else:
                i += 1
            letztes = "`"
            yield anfang, i, "".join(wert)
            continue
        if z == "/" and (letztes in _VOR_REGEX or letztes == "" or re.search(
                r"(?:return|typeof|case)\s*$", text[max(0, i - 8):i])):
            i += 1
            klasse = False
            while i < n and (text[i] != "/" or klasse):
                if text[i] == "\\":
                    i += 2
                    continue
                if text[i] == "[":
                    klasse = True
                elif text[i] == "]":
                    klasse = False
                elif text[i] == "\n":
                    break
                i += 1
            i += 1
            letztes = "/"
            continue
        if stapel:
            if z == "{":
                stapel[-1] += 1
            elif z == "}":
                stapel[-1] -= 1
        if not z.isspace():
            letztes = z if not (z.isalnum() or z in "_$") else "a"
        i += 1


#: Was ein Literal davor zu keinem Text der Oberfläche macht: ein Modul, das
#: es einführt, ein Vergleich, ein Fehler für die Konsole, eine Messmarke.
_KEIN_TEXT_DAVOR = re.compile(
    r"(?:\bimport|\bfrom|===|!==|\bcase|\bError\(|\bconsole\.\w+\(|\bperformance\.\w+\()\s*$")


def _ist_schluessel_js(text: str, anfang: int, ende: int) -> bool:
    """Ob das Literal von ``anfang`` bis ``ende`` ein Schlüssel ist oder für die Konsole."""
    davor = text[max(0, anfang - 40):anfang]
    if _KEIN_TEXT_DAVOR.search(davor):
        return True
    danach = text[ende:ende + 3].lstrip()
    vorher = davor.rstrip()[-1:]
    return (danach.startswith(":") and vorher in "{,") or (vorher == "[" and danach[:1] == "]")


def _texte_js(pfad: Path) -> Iterator[Tuple[int, str]]:
    text = pfad.read_text(encoding="utf-8")
    vorlagen_stellen = [(a, e) for _, a, e in seitensprache.stellen_in(text, _relativ(pfad))]
    beginn = 0          # wo die Zeichenkette in Backticks begann, deren Stück nach ${…} folgt
    for anfang, ende, wert in _literale_js(text):
        if text[anfang] != "}":
            beginn = anfang
        # Ein Stück nach ${…} gehört zur Zeichenkette davor: steht sie in
        # Error(…), ist es auch kein Text der Oberfläche.
        if any(a <= anfang < e for a, e in vorlagen_stellen) \
                or _ist_schluessel_js(text, beginn, ende):
            continue
        yield text.count("\n", 0, anfang) + 1, wert


class _Html(HTMLParser):
    """
    Die Texte einer Seite: ihr Inhalt und was ``title``, ``aria-label`` und
    Co. sagen -- ausser was ``data-t`` zum Übersetzen markiert
    (:mod:`opencivil.web.seitensprache`) und was ein Element mit eigenem
    ``lang`` bewusst in seiner Sprache hält, wie der Ladeschirm, der vor der
    Sprache steht.
    """

    ATTRIBUTE = ("title", "aria-label", "placeholder", "alt")
    OHNE = ("template", "script", "style")
    LEER = ("area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta",
            "source", "track", "wbr")

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.texte: List[Tuple[int, str]] = []
        self._stapel: List[Tuple[str, bool, bool]] = []   # je Element: Tag, übergangen, Text markiert

    def _uebergangen(self) -> bool:
        return any(aus for _, aus, _ in self._stapel)

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        werte = dict(attrs)
        markiert = (werte.get("data-t") or "").split()
        aus = tag in self.OHNE or (tag != "html" and "lang" in werte)
        if not (aus or self._uebergangen()):
            self.texte += [(self.getpos()[0], wert) for name, wert in attrs
                           if name in self.ATTRIBUTE and wert and name not in markiert]
        if tag not in self.LEER:
            self._stapel.append((tag, aus, "text" in markiert))

    def handle_endtag(self, tag: str) -> None:
        while self._stapel:
            if self._stapel.pop()[0] == tag:
                break

    def handle_data(self, data: str) -> None:
        markiert = bool(self._stapel) and self._stapel[-1][2]
        if data.strip() and not markiert and not self._uebergangen():
            self.texte.append((self.getpos()[0], data.strip()))


def _texte_html(pfad: Path) -> Iterator[Tuple[int, str]]:
    leser = _Html()
    leser.feed(pfad.read_text(encoding="utf-8"))
    yield from leser.texte


def seitendateien() -> List[Path]:
    """Die Module der Seite ausser ``sprache.js``, das die Sprache selbst führt."""
    return [p for p in sorted(JS.glob("*.js")) if p != seitensprache.SPRACHMODUL]


#: Der Index eines Formelzeichens und ein Name in ``\\mathrm{…}``: ``N_{Ed,\\text{quasi-ständig}}``,
#: ``\\mathrm{Litze}`` -- ein Formelzeichen bleibt in jeder Sprache (Benutzer, 2026-12-17).
INDEX = re.compile(r"_\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\}|\\mathrm\{[^{}]*\}")


def ist_normstelle(text: str) -> bool:
    """
    Ob ``text`` eine Normstelle ist, deren Wörter der Kern am Ausgang
    übersetzt (:mod:`opencivil.core.sprache.normstelle`): mit einer Nummer
    oder «nach Vorgabe», und jedes Wort im Wortschatz -- oder einer der
    Namen, die bleiben (:data:`~opencivil.core.sprache.normstelle.BLEIBT`). Bis 2026-12-17 zählte
    nicht, was an ``referenz=`` stand -- auch was der Wortschatz nicht kennt.
    """
    return text in BLEIBT or (bool(re.search(r"\d|nach Vorgabe", text))
            and not unbekannte_woerter(text, set(sprachmodul("en").NORMSTELLE)))


def _zaehlt(text: str) -> bool:
    """
    Ob ``text`` ausserhalb einer Vorlage deutsch ist und so am Ausgang ankäme
    -- ohne den Index seiner Formelzeichen (:data:`INDEX`) und ohne
    Normstelle.
    """
    return deutsch(INDEX.sub(" ", text)) and not ist_normstelle(text)


def ausserhalb() -> Dict[str, int]:
    """Je Modul mit deutschen Texten ausserhalb einer Vorlage, wie viele es sind."""
    zahlen = {}
    for pfad in kerndateien():
        n = sum(1 for _, text in _texte_python(pfad) if _zaehlt(text))
        if n:
            zahlen[_relativ(pfad)] = n
    for pfad in [*seitendateien(), SEITE]:
        n = sum(1 for _, text in _texte(pfad) if deutsch(text))
        if n:
            zahlen[_relativ(pfad)] = n
    return zahlen


def _texte(pfad: Path) -> Iterator[Tuple[int, str]]:
    """Die Texte einer Datei des Kerns oder der Seite, mit ihrer Zeile."""
    lesen = {".js": _texte_js, ".html": _texte_html}.get(pfad.suffix, _texte_python)
    return lesen(pfad)


def ausserhalb_in(pfad: Path) -> List[Tuple[int, str]]:
    """Die deutschen Texte eines Moduls ausserhalb einer Vorlage, mit ihrer Zeile."""
    return sorted((zeile, text) for zeile, text in _texte(pfad) if _zaehlt(text))


# ===========================================================================
# Die Tafeln der Sprachen bearbeiten
# ===========================================================================


def literal(text: str, einzug: int) -> str:
    """
    ``text`` als Literal in doppelten Anführungen, über Zeilen gebrochen, wo
    es mit ``einzug`` über :data:`BREITE` ginge -- dann in Klammern, je Zeile
    ein Stück.
    """
    q = lambda s: json.dumps(s, ensure_ascii=False)  # noqa: E731
    if einzug + len(q(text)) + 2 <= BREITE - 1:
        return q(text)
    breite = BREITE - 1 - (einzug + 4) - 2
    teile = textwrap.wrap(text, breite, drop_whitespace=False, break_on_hyphens=False,
                          replace_whitespace=False)
    if "".join(teile) != text:
        return q(text)
    innen = " " * (einzug + 4)
    return "(\n" + "\n".join(innen + q(s) for s in teile) + ")"


def paketdatei(sprache: str) -> Path:
    """Die Datei, die die Teile einer Sprache zusammenlegt; dort steht ``ZU_PRUEFEN``."""
    return TAFELN / sprache / "__init__.py"


def teildatei(sprache: str, gebiet_: str) -> Path:
    """Der Teil der Tafel von ``sprache`` für die Sätze eines Gebiets (:func:`gebiet`)."""
    return TAFELN / sprache / "saetze" / f"{gebiet_}.py"


def teildateien(sprache: str) -> List[Path]:
    """Die Teile der Tafel einer Sprache."""
    return sorted(p for p in (TAFELN / sprache / "saetze").glob("*.py") if p.stem != "__init__")


#: Wie ein neuer Teil beginnt -- ohne Docstring (:mod:`opencivil.core.sprache.teile`).
_TEIL = """# Die Sätze aus {wo}, Sprache «{sprache}»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {{
}}
"""


def _herkunft(gebiet_: str) -> str:
    """Woher die Sätze eines Gebiets kommen, als Pfad."""
    if gebiet_.startswith("seite_"):
        return f"web/js/{gebiet_[len('seite_'):]}*.js"
    return "opencivil/*.py" if gebiet_ == "allgemein" else f"opencivil/{gebiet_}/"


def _eintrag(deutsch: str, uebersetzt: str) -> str:
    """Ein Eintrag in ``SAETZE``: auf einer Zeile, wo er passt, sonst der Satz unter der Vorlage."""
    q = lambda s: json.dumps(s, ensure_ascii=False)  # noqa: E731
    zeile = f"    {q(deutsch)}: {q(uebersetzt)},"
    if len(zeile) <= BREITE:
        return zeile
    return f"    {literal(deutsch, 4)}:\n        {literal(uebersetzt, 8)},"


def eintragen(sprache: str, saetze: Dict[str, str]) -> Dict[str, int]:
    """
    Trägt Übersetzungen ein, je deutsche Vorlage in den Teil ihres Gebiets,
    am Ende seines ``SAETZE``; einen Teil, den es noch nicht gibt, legt es an.
    Prüfen muss der Aufrufer vorher (``werkzeug/sprache_eintragen.py``).
    Gibt je Gebiet zurück, wie viele es wurden.
    """
    je_gebiet: Dict[str, List[str]] = {}
    for deutsch, uebersetzt in saetze.items():
        wo = gebiet_von(deutsch)
        if wo is None:
            raise LookupError(f"«{deutsch}» ist keine Vorlage des Werkzeugs.")
        je_gebiet.setdefault(wo, []).append(_eintrag(deutsch, uebersetzt))
    for wo, eintraege in je_gebiet.items():
        pfad = teildatei(sprache, wo)
        if not pfad.exists():
            pfad.write_text(_TEIL.format(wo=_herkunft(wo), sprache=sprache),
                            encoding="utf-8")
        text = pfad.read_text(encoding="utf-8")
        knoten = _dict_von(ast.parse(text), "SAETZE")
        schluss = _stelle(text, knoten.end_lineno, knoten.end_col_offset - 1)
        anfang = text.rfind("\n", 0, schluss) + 1
        pfad.write_text(text[:anfang] + "\n".join(eintraege) + "\n" + text[anfang:],
                        encoding="utf-8")
    return {wo: len(e) for wo, e in sorted(je_gebiet.items())}


def _dict_von(baum: ast.Module, name: str) -> ast.AST:
    for knoten in baum.body:
        ziel = (knoten.target if isinstance(knoten, ast.AnnAssign) else
                knoten.targets[0] if isinstance(knoten, ast.Assign) else None)
        if isinstance(ziel, ast.Name) and ziel.id == name:
            return knoten.value
    raise LookupError(f"{name} fehlt.")


def _stelle(text: str, zeile: int, spalte: int) -> int:
    """Die Stelle im Text zu Zeile (ab 1) und Spalte (in Bytes, wie ``ast`` sie zählt)."""
    zeilen = text.splitlines(keepends=True)
    vorher = sum(len(z) for z in zeilen[:zeile - 1])
    return vorher + len(zeilen[zeile - 1].encode("utf-8")[:spalte].decode("utf-8"))


def _ersetzen(text: str, knoten: ast.AST, neu: str) -> str:
    anfang = _stelle(text, knoten.lineno, knoten.col_offset)
    ende = _stelle(text, knoten.end_lineno, knoten.end_col_offset)
    return text[:anfang] + neu + text[ende:]


def schluessel_ersetzen(sprache: str, alt: str, neu: str) -> None:
    """Gibt der Übersetzung von ``alt`` in ``sprache`` den deutschen Satz ``neu``, in ihrem Teil."""
    for pfad in teildateien(sprache):
        text = pfad.read_text(encoding="utf-8")
        saetze = _dict_von(ast.parse(text), "SAETZE")
        for schluessel in saetze.keys:
            if isinstance(schluessel, ast.Constant) and schluessel.value == alt:
                pfad.write_text(_ersetzen(text, schluessel, literal(neu, schluessel.col_offset)),
                                encoding="utf-8")
                return
    raise LookupError(f"«{alt}» hat in «{sprache}» keine Übersetzung.")


def teil_mit(sprache: str, deutsch: str) -> Optional[Path]:
    """Der Teil der Tafel von ``sprache``, in dem ``deutsch`` übersetzt ist -- ``None``, wo nirgends."""
    for pfad in teildateien(sprache):
        saetze = _dict_von(ast.parse(pfad.read_text(encoding="utf-8")), "SAETZE")
        if any(isinstance(k, ast.Constant) and k.value == deutsch for k in saetze.keys):
            return pfad
    return None


def eintrag_entfernen(sprache: str, deutsch: str) -> None:
    """
    Nimmt die Übersetzung von ``deutsch`` aus ihrem Teil, mit ihren Zeilen --
    auch einem Satz, der in Klammern über mehrere Zeilen umbricht
    (:func:`literal`).
    """
    pfad = teil_mit(sprache, deutsch)
    if pfad is None:
        raise LookupError(f"«{deutsch}» hat in «{sprache}» keine Übersetzung.")
    text = pfad.read_text(encoding="utf-8")
    saetze = _dict_von(ast.parse(text), "SAETZE")
    k, v = next((k, v) for k, v in zip(saetze.keys, saetze.values)
                if isinstance(k, ast.Constant) and k.value == deutsch)
    anfang = _stelle(text, k.lineno, k.col_offset)
    davor = text[:anfang].rstrip()
    if davor.endswith("("):
        anfang = len(davor) - 1
    anfang = text.rfind("\n", 0, anfang) + 1
    ende = _stelle(text, v.end_lineno, v.end_col_offset)
    ende += re.match(r"\)?,?[ \t]*\n?", text[ende:]).end()
    pfad.write_text(text[:anfang] + text[ende:], encoding="utf-8")


def zu_pruefen(sprache: str) -> Set[str]:
    """
    Die Sätze unter ``ZU_PRUEFEN`` in ``sprache``, wie sie jetzt in der Datei
    stehen -- nicht wie das Modul sie beim Laden las: wer mehrere Sätze
    nacheinander nachzieht, verlöre sonst alle ausser dem letzten.
    """
    knoten = _dict_von(ast.parse(paketdatei(sprache).read_text(encoding="utf-8")), "ZU_PRUEFEN")
    return set(ast.literal_eval(knoten.args[0])) if knoten.args else set()


def zu_pruefen_setzen(sprache: str, saetze: Set[str]) -> None:
    """Schreibt ``ZU_PRUEFEN`` in ``sprache`` neu: die deutschen Sätze, sortiert."""
    pfad = paketdatei(sprache)
    text = pfad.read_text(encoding="utf-8")
    knoten = _dict_von(ast.parse(text), "ZU_PRUEFEN")
    if not saetze:
        neu = "frozenset()"
    else:
        neu = "frozenset({\n" + "".join(f"    {literal(s, 4)},\n" for s in sorted(saetze)) + "})"
    pfad.write_text(_ersetzen(text, knoten, neu), encoding="utf-8")


def main() -> int:
    """
    ``python3 werkzeug/sprachquellen.py <datei> …`` zeigt die deutschen Texte
    der Dateien ausserhalb einer Vorlage, mit ihrer Zeile; ohne Datei je
    Modul ihre Zahl, die meisten zuerst.
    """
    if len(sys.argv) > 1:
        for name in sys.argv[1:]:
            pfad = Path(name).resolve()
            for zeile, text in ausserhalb_in(pfad):
                print(f"{_relativ(pfad)}:{zeile}: {text}")
        return 0
    zahlen = ausserhalb()
    for modul, zahl in sorted(zahlen.items(), key=lambda kv: (-kv[1], kv[0])):
        print(f"{zahl:5d}  {modul}")
    print(f"{sum(zahlen.values()):5d}  in {len(zahlen)} Modulen")
    return 0


if __name__ == "__main__":
    sys.exit(main())
