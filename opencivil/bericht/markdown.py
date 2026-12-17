"""
opencivil/bericht/markdown.py -- Ausgabe einer Loesung als Markdown.

VERANTWORTUNG:
Setzt den Bericht (:func:`opencivil.bericht.gliederung.bericht`) als
Markdown -- fuer GitHub, Obsidian, Jupyter, Pandoc oder ein Wiki. Was darin
steht, entscheidet die Gliederung; hier wird es nur gesetzt, mit einer Tafel
wie beim Konsolenbericht und beim LaTeX-Dokument.

FORMELN:
Markdown hat keine eigene Formelsprache. Wer Formeln kann, liest LaTeX-Mathe
zwischen ``$...$`` und ``$$...$$`` -- also stehen die Formeln hier genau so
wie im LaTeX-Dokument. Nur Text und Tabellen sind Markdown.

EIGENSTAENDIG NUTZBAR::

    from opencivil.bericht.markdown import als_markdown
    print(als_markdown(loesung, titel="Decke über EG"))
"""

from __future__ import annotations

import re
from typing import TYPE_CHECKING, List, Optional

from opencivil.bericht.gliederung import BERECHNUNG, bericht
from opencivil.core.latex import Mathe, Zelle
from opencivil.core.protokoll import (
    Block, GleichungBlock, HinweisBlock, Protokoll, TabellenBlock, Tafel,
    TextBlock, TitelBlock, darstellen,
)
from opencivil.core.rechenwerk import Loesung
from opencivil.core.sprache import auf

if TYPE_CHECKING:
    from opencivil.projekt import Aufbau

#: Was Markdown oder Obsidian auch mitten in einem Satz als Auszeichnung
#: lesen, ausser Betonung und Code. ``$`` gehoert dazu: wer Formeln kann,
#: laese sonst zwischen zwei Betraegen eine Formel. Eine eckige Klammer
#: allein nicht: ohne ``(...)`` dahinter ist sie ohnehin Text, und ``\[``
#: laese MathJax (etwa in Jupyter) als Anfang einer Formel.
_ZEICHEN = re.compile(r"([\\$<|])")

#: Was Obsidian doppelt liest: ``%%`` beginnt einen Kommentar, ``==`` eine
#: Markierung, ``[[`` einen Verweis.
_DOPPELT = re.compile(r"%%|==|\[\[")

#: Was nur der Bericht maskiert: Betonung und Code, dazu ``>``. Die
#: Docstrings im Notizbuch betonen mit Absicht.
_IM_BERICHT = re.compile(r"([`*_>])")

#: Am Anfang eines Absatzes waere «2. Lage» eine nummerierte Liste, ein
#: «-» oder «+» eine Aufzaehlung und ein «#» eine Ueberschrift.
_ZAHL_AM_ANFANG = re.compile(r"^(\d+)\.")


def ohne_auszeichnung(text: str) -> str:
    """
    Maskiert, was Markdown oder Obsidian mitten in einem Satz lesen -- ausser
    Betonung und Code: fuer Text, der betonen darf, wie die Docstrings im
    Notizbuch (:mod:`opencivil.notizbuch.bibliothek`).
    """
    text = _ZEICHEN.sub(r"\\\1", text)
    return _DOPPELT.sub(lambda m: "\\" + m[0][0] + "\\" + m[0][1], text)


def text_markdown(text: str) -> str:
    """Maskiert Text, sodass er als Text dasteht und nicht als Auszeichnung."""
    return _IM_BERICHT.sub(r"\\\1", ohne_auszeichnung(text))


def absatz_markdown(text: str) -> str:
    """Wie :func:`text_markdown`, fuer Text, der einen Absatz beginnt."""
    text = _ZAHL_AM_ANFANG.sub(r"\1\\.", text_markdown(text))
    return "\\" + text if text[:1] in ("-", "+", "#") else text


def formel_in_zelle(latex: str) -> str:
    """
    Eine Formel fuer eine Tabellenzelle, zwischen ``$``.

    Ein ``|`` teilte die Zelle auch mitten in einer Formel -- die Tabelle wird
    zerlegt, bevor irgendwer die Formel liest. Darum als ``\\vert``.
    """
    return "$" + latex.replace(r"\|", r"\Vert ").replace("|", r"\vert ") + "$"


def _zelle(zelle: Zelle) -> str:
    """Eine Tabellenzelle: Text maskiert, eine Formel zwischen ``$``."""
    if isinstance(zelle, Mathe):
        return formel_in_zelle(zelle.latex)
    return text_markdown(zelle)


_SPALTE = {"l": ":---", "L": ":---", "c": ":---:", "r": "---:"}


def _ueberschrift(stufe: int, text: str) -> List[str]:
    """Markdown kennt sechs Stufen; tiefer bleibt es bei der sechsten."""
    return [f"{'#' * min(stufe, 6)} {text_markdown(text)}", ""]


def _titel(block: TitelBlock) -> List[str]:
    # Stufe 1 ist der Kopftitel des Berichts, die Abschnitte beginnen darunter.
    return _ueberschrift(block.ebene + 1, block.text)


def _text(block: TextBlock) -> List[str]:
    return [absatz_markdown(block.text), ""]


def _gleichung(block: GleichungBlock) -> List[str]:
    zeilen = []
    if block.titel:
        referenz = f" *({text_markdown(block.referenz)})*" if block.referenz else ""
        zeilen += [f"**{text_markdown(block.titel)}**{referenz}", ""]
    return zeilen + ["$$", block.latex, "$$", ""]


def _tabelle(block: TabellenBlock) -> List[str]:
    spalten = block.ausrichtung or "r" * len(block.kopf)
    zeilen = [f"**{text_markdown(block.titel)}**", ""] if block.titel else []
    zeilen.append("| " + " | ".join(_zelle(z) for z in block.kopf) + " |")
    zeilen.append("| " + " | ".join(_SPALTE[a] for a in spalten) + " |")
    zeilen += ["| " + " | ".join(_zelle(z) for z in zeile) + " |"
               for zeile in block.zeilen]
    return zeilen + [""]


def _hinweis(block: HinweisBlock) -> List[str]:
    return [f"> **{text_markdown(block.beschriftung)}:** {text_markdown(block.text)}", ""]


#: Je Blockart, wie Markdown sie setzt -- jede als Zeilen, mit Leerzeile danach.
TAFEL: Tafel[List[str]] = {
    TitelBlock: _titel,
    TextBlock: _text,
    GleichungBlock: _gleichung,
    TabellenBlock: _tabelle,
    HinweisBlock: _hinweis,
}


def protokoll_zeilen(protokoll: Protokoll, sprache: str = "de") -> List[str]:
    return [zeile for teil in darstellen(protokoll, TAFEL, sprache) for zeile in teil]


def block_markdown(block: Block) -> str:
    """
    Ein einzelner Block, wie er im Markdown-Bericht steht -- fuer den
    Kopierknopf an diesem Block. Aus derselben Tafel, damit Knopf und
    Dokument dasselbe liefern.
    """
    return "\n".join(TAFEL[type(block)](block)).strip("\n")


def als_markdown(
    loesung: Loesung,
    titel: str = BERECHNUNG,
    untertitel: str = "",
    *,
    aufbau: Optional["Aufbau"] = None,
    sprache: str = "de",
) -> str:
    """Der ganze Bericht als Markdown -- mit ``aufbau`` die Nachweise je Platte."""
    protokoll = bericht(loesung, titel=titel, aufbau=aufbau)
    kopf = _ueberschrift(1, auf(protokoll.kopftitel, sprache))
    if untertitel:
        kopf += [f"*{text_markdown(auf(untertitel, sprache))}*", ""]
    return "\n".join(kopf + protokoll_zeilen(protokoll, sprache)).rstrip("\n") + "\n"
