"""
opencivil/bericht/konsole.py -- Ausgabe einer Loesung auf der Konsole.

VERANTWORTUNG:
Macht das Backend fuer sich allein bedienbar. Die LaTeX-Formeln des Berichts
werden roh ausgegeben -- nicht gesetzt, sondern als Quelltext, damit man sie
lesen, pruefen und direkt weiterverwenden kann. Nur die Zusammenfassung
schreibt sie als lesbaren Text (:func:`zusammenfassung`).

Der Bericht ist reine Darstellung: was darin steht und in welcher Folge,
legt :func:`opencivil.bericht.gliederung.bericht` fest -- fuer die Konsole
wie fuer das LaTeX-Dokument. Hier wird es nur als Text gesetzt.

EIGENSTAENDIG NUTZBAR::

    from opencivil.bericht.konsole import drucke
    drucke(loesung, titel="Materialkennwerte C30/37")
"""

from __future__ import annotations

import shutil
from typing import TYPE_CHECKING, Callable, Iterable, List, Optional, TextIO

from opencivil.bericht.gliederung import BERECHNUNG, bericht
from opencivil.core.klartext import klartext
from opencivil.core.protokoll import (
    GleichungBlock, HinweisArt, HinweisBlock, Protokoll, TabellenBlock, Tafel,
    TextBlock, TitelBlock, darstellen, uebersetzt,
)
from opencivil.core.latex import Mathe, Zelle
from opencivil.core.rechenwerk import Loesung
from opencivil.core.sprache import T, auf

if TYPE_CHECKING:
    from opencivil.bericht.zusammenfassung import Karte, Zusammenfassung
    from opencivil.projekt import Aufbau

_BREITE = min(shutil.get_terminal_size((100, 24)).columns, 100)


# ===========================================================================
# Hilfen
# ===========================================================================


def _linie(zeichen: str = "-") -> str:
    return zeichen * _BREITE


def _ueberschrift(text: str, zeichen: str = "=") -> List[str]:
    return [_linie(zeichen), text, _linie(zeichen)]


def _umbrechen(text: str, einzug: int = 0) -> List[str]:
    """Bricht Fliesstext auf die Terminalbreite um."""
    import textwrap

    breite = max(_BREITE - einzug, 20)
    return [
        " " * einzug + zeile
        for zeile in textwrap.wrap(text, breite) or [""]
    ]


# ===========================================================================
# Protokoll
# ===========================================================================


def protokoll_zeilen(protokoll: Protokoll, sprache: str = "de") -> List[str]:
    """Wandelt eine Mitschrift in Konsolenzeilen um."""
    return [zeile for teil in darstellen(protokoll, TAFEL, sprache) for zeile in teil]


def _titel(block: TitelBlock) -> List[str]:
    if block.ebene <= 1:
        return [""] + _ueberschrift(block.text)
    return ["", block.text, "-" * len(block.text)]


def _text(block: TextBlock) -> List[str]:
    return [""] + _umbrechen(block.text, 0)


def _gleichung(block: GleichungBlock) -> List[str]:
    zeilen = [""]
    if block.titel:
        nachweis = f"   [{block.referenz}]" if block.referenz else ""
        zeilen.append(f"{block.titel}{nachweis}")
    return zeilen + [f"    {teil}" for teil in block.latex.splitlines()]


def _tabelle(block: TabellenBlock) -> List[str]:
    zeilen = [""] + ([block.titel] if block.titel else [])
    return zeilen + _tabelle_zeilen(block, 4)


_MARKE = {HinweisArt.INFO: "i", HinweisArt.WARNUNG: "!", HinweisArt.ANNAHME: "*"}


def _hinweis(block: HinweisBlock, einzug: int = 0) -> List[str]:
    return _umbrechen(f"[{_MARKE[block.art]}] {block.beschriftung}: {block.text}", einzug)


#: Je Blockart, wie die Konsole sie setzt -- jede als Zeilen.
TAFEL: Tafel[List[str]] = {
    TitelBlock: _titel,
    TextBlock: _text,
    GleichungBlock: _gleichung,
    TabellenBlock: _tabelle,
    HinweisBlock: _hinweis,
}


def _zelle(zelle: Zelle) -> str:
    """Text wie er ist; eine Formel als Quelltext, wie ueberall auf der Konsole."""
    return zelle.latex if isinstance(zelle, Mathe) else zelle


def _tabelle_zeilen(block: TabellenBlock, einzug: int,
                    als_text: Callable[[Zelle], str] = _zelle) -> List[str]:
    """
    Setzt die Tabelle als Text -- Spaltenbreiten nach dem laengsten Eintrag,
    jede Zelle, wie ``als_text`` sie schreibt.

    Zahlen rechts, Text links, wenn die Tabelle es sagt (``ausrichtung`` wie
    in LaTeX, ``l``, ``c`` oder ``r`` je Spalte). Ohne Angabe alles rechts.
    Frueher galt immer rechts, auch wo die Tabelle ``l`` verlangte -- im
    LaTeX-Dokument stand sie richtig, auf der Konsole nicht.
    """
    setzen = {"l": str.ljust, "L": str.ljust, "c": str.center}
    alle = [[als_text(z) for z in block.kopf]] + [[als_text(z) for z in zeile]
                                                  for zeile in block.zeilen]
    breiten = [max(len(z[i]) for z in alle) for i in range(len(block.kopf))]
    ausrichtung = (block.ausrichtung or "").ljust(len(breiten), "r")
    vorspann = " " * einzug

    def zeile(zellen: Iterable[str]) -> str:
        return (vorspann + "  ".join(
            setzen.get(a, str.rjust)(t, b)
            for t, b, a in zip(zellen, breiten, ausrichtung))).rstrip()

    ausgabe = [zeile(alle[0]), vorspann + "  ".join("-" * b for b in breiten)]
    ausgabe.extend(zeile(z) for z in alle[1:])
    return ausgabe


# ===========================================================================
# Zusammenfassung
# ===========================================================================


def zusammenfassung(zusammenfassung: "Zusammenfassung", sprache: str = "de") -> str:
    """
    Je Bauteil seine Karten -- die Zusammenfassung der Oberflaeche, fuer die
    Konsole: je Karte ihr Titel, darunter ihre Gleichungen und Tabellen und
    ihre Saetze, mit der Marke wie im Bericht.

    Welche Karten dastehen, entscheidet
    :func:`opencivil.bericht.zusammenfassung.karten`; hier wird nur gesetzt.
    Anders als im Bericht stehen die Formeln als lesbarer Text da: eine
    Zusammenfassung liest man auf einen Blick, auch in der App «Python». Bis
    2026-12-11 baute die Konsole ihre eigene Tabelle der Nachweise, mit einer
    Spalte fuer das Urteil, und liess alles andere weg.
    """
    zeilen: List[str] = []
    for bauteil in zusammenfassung.bauteile:
        if bauteil.name:
            name = auf(bauteil.name, sprache)
            zeilen += [name, "=" * len(name)]
        for karte in bauteil.karten:
            zeilen += _karte(karte, sprache)
        zeilen.append("")

    if zusammenfassung.gefuehrt:
        zeilen.append(auf(zusammenfassung.satz, sprache))
    if zusammenfassung.warnungen:
        zeilen += ["", auf(T("Hinweise:"), sprache)]
        zeilen += [f"  - {w}" for w in auf(zusammenfassung.warnungen, sprache)]
    return "\n".join(zeilen).rstrip() + "\n"


def _karte(karte: "Karte", sprache: str) -> List[str]:
    """Eine Karte: ihr Titel, eingerueckt darunter ihre Bloecke ohne Titel und ihre Saetze."""
    zeilen = ["", auf(karte.titel, sprache)]
    for block in (uebersetzt(b, sprache) for b in karte.bloecke):
        if isinstance(block, TabellenBlock):
            zeilen += _tabelle_zeilen(block, 2, _klarzelle)
        else:
            zeilen += [f"  {zeile}" for zeile in _klar(block.latex).splitlines()]
    for satz in karte.saetze:
        block = uebersetzt(satz.block(), sprache)
        zeilen += (_hinweis(block, 2) if isinstance(block, HinweisBlock)
                   else _umbrechen(block.text, 2))
    return zeilen


def _klar(latex: str) -> str:
    """Eine Formel als lesbarer Text (:func:`~opencivil.core.klartext.klartext`), sonst roh."""
    text = klartext(latex)
    return latex if text is None else text


def _klarzelle(zelle: Zelle) -> str:
    """Eine Zelle der Zusammenfassung: Text, wie er ist, eine Formel lesbar und in einer Zeile."""
    return "   ".join(_klar(zelle.latex).splitlines()) if isinstance(zelle, Mathe) else zelle


# ===========================================================================
# Ausgabe
# ===========================================================================


def als_text(
    loesung: Loesung,
    titel: str = BERECHNUNG,
    *,
    aufbau: Optional["Aufbau"] = None,
    sprache: str = "de",
) -> str:
    """Der ganze Bericht als Text -- mit ``aufbau`` die Nachweise je Platte."""
    protokoll = bericht(loesung, titel=titel, aufbau=aufbau)
    return "\n".join(_ueberschrift(auf(protokoll.kopftitel, sprache))
                     + protokoll_zeilen(protokoll, sprache))


def drucke(
    loesung: Loesung,
    titel: str = BERECHNUNG,
    datei: Optional[TextIO] = None,
    *,
    aufbau: Optional["Aufbau"] = None,
    sprache: str = "de",
) -> None:
    """Schreibt den Bericht auf die Konsole (oder einen anderen Datenstrom)."""
    print(als_text(loesung, titel, aufbau=aufbau, sprache=sprache), file=datei)
