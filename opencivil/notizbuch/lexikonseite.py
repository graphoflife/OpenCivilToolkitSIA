"""
opencivil/notizbuch/lexikonseite.py -- die Seite «Lexikon» des Notizbuchs.

VERANTWORTUNG:
Zeigt die Fachbegriffe (:mod:`opencivil.core.sprache.lexikon`) zum
Durchlesen: je Begriff eine Zeile, in jeder Sprache mit Artikel, Einzahl und
Mehrzahl, so wie ein Satz sie setzt -- «la dalle · les dalles». Was unsicher
ist, trägt ein «?» und steht darunter mit seinem Grund; jede Quelle steht
einmal, mit den Begriffen, die aus ihr kommen. Ändert man ein Wort in der
Tafel seiner Sprache, schreibt ``python3 -m opencivil.web.bruecke`` die
Seite neu.
"""

from __future__ import annotations

from typing import Dict, List

from opencivil.core.sprache import SPRACHEN
from opencivil.core.sprache.lexikon import aufgeloest, woerter
from opencivil.notizbuch.namen import sortierschluessel
from opencivil.notizbuch.tresor import Seite

PFAD = "Lexikon.md"

#: Je Sprache die Formen einer Zelle: mit bestimmtem Artikel, wo sie einen hat.
_FORMEN = {"de": ("der", "pl"), "en": ("sg", "pl"), "fr": ("le", "les"), "it": ("il", "i")}

#: Die Mehrzahl mit Artikel, wo der Artikel nicht in der Form steckt.
_ARTIKEL_MEHRZAHL = {"de": "die "}


def _zelle(schluessel: str, sprache: str) -> str:
    """Ein Begriff in einer Sprache: «la dalle · les dalles», mit «?», wo unsicher."""
    wort = woerter(sprache).get(schluessel)
    if wort is None:
        return "–"
    einzahl, mehrzahl = (aufgeloest(f"[{schluessel}:{form}]", sprache)
                         for form in _FORMEN[sprache])
    mehrzahl = _ARTIKEL_MEHRZAHL.get(sprache, "") + mehrzahl
    zelle = einzahl if einzahl == mehrzahl else f"{einzahl} · {mehrzahl}"
    return f"{zelle} ?" if wort.unsicher else zelle


def rumpf() -> str:
    """Der Text der Seite."""
    sprachen = tuple(SPRACHEN)
    begriffe = sorted(woerter("de"), key=sortierschluessel)
    zeilen = [
        "Die Fachbegriffe des Werkzeugs in seinen vier Sprachen, mit Artikel,",
        "Einzahl und Mehrzahl, wie ein Satz sie setzt. Ein Satz nennt einen",
        "Begriff über das Lexikon, nie als Wort: ändert sich hier ein Wort, folgen",
        "alle Sätze. Die Wörter stehen je Sprache unter `WOERTER` in",
        "`opencivil/core/sprache/<sprache>/woerter.py`; diese Seite schreibt",
        "`python3 -m opencivil.web.bruecke` aus ihnen.",
        "",
        "Gesucht haben Helfer auf öffentlichen Seiten (2026-12-12): IATE, Wikidata,",
        "die Handbücher von Dlubal, Seiten des Bundes. TERMDAT liess sich ohne",
        "Browser nicht lesen, die SIA-Normen liegen hier nur deutsch vor. Ein «?»",
        "heisst darum: unsicher – die Quellen sind sich nicht einig, der Begriff",
        "stand nur in den Auszügen einer Suche, oder er ist nicht nachgeschlagen,",
        "sondern aus dem Fachgebrauch gewählt. Warum, steht unter der Tafel.",
        "",
        f"{len(begriffe)} Begriffe.",
        "",
        "| " + " | ".join(SPRACHEN[s] for s in sprachen) + " |",
        "|" + "---|" * len(sprachen),
    ]
    for schluessel in begriffe:
        zeilen.append("| " + " | ".join(_zelle(schluessel, s) for s in sprachen) + " |")
    unsicher = [(schluessel, s, woerter(s)[schluessel].unsicher)
                for schluessel in begriffe for s in sprachen
                if schluessel in woerter(s) and woerter(s)[schluessel].unsicher]
    if unsicher:
        zeilen += ["", "## Unsicher", ""]
        zeilen += [f"- **{schluessel}**, {SPRACHEN[s]}: {grund}"
                   for schluessel, s, grund in unsicher]
    quellen: Dict[str, List[str]] = {}
    for schluessel in begriffe:
        for s in sprachen:
            wort = woerter(s).get(schluessel)
            if wort is not None and wort.quelle and s != "de":
                quellen.setdefault(wort.quelle, []).append(f"{schluessel} ({s})")
    if quellen:
        zeilen += ["", "## Quellen", ""]
        for quelle in sorted(quellen, key=sortierschluessel):
            zeilen.append(f"- {quelle}: {', '.join(quellen[quelle])}")
    return "\n".join(zeilen)


def seite() -> Seite:
    """Die Seite «Lexikon»."""
    return Seite(pfad=PFAD, art="lexikon", rumpf=rumpf())
