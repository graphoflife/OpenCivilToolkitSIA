"""
opencivil/fassung.py -- welche Fassung des Werkzeugs das ist, und was jede neu bringt.

VERANTWORTUNG:
Die Nummer der Fassung steht hier und nur hier (Plan vom 2026-12-04,
Schritt 2): «1.0», «1.1», eine reine Korrektur «1.0.1». Sie nennt die
zuletzt freigegebene Fassung. Gesetzt wird sie im Commit einer Freigabe,
und bis zur nächsten bleibt sie stehen -- was dazwischen auf ``main``
dazukommt, ist noch keine Fassung. Bis zur ersten Freigabe, 1.0 am
2026-12-05, war sie ``None``.

Die Brücke (:mod:`opencivil.web.bruecke`) schreibt sie in ``web/index.html``,
für «Über» und die Einstellungen; der MCP-Zugang nennt sie in
``initialize``. Die Datenfassung, die Form gespeicherter Dateien, ist eine
eigene Zahl (:mod:`opencivil.projekt.datenfassung`): sie steigt mit jeder
Änderung dieser Form, auch zwischen zwei Freigaben.

DIE MARKE:
Eine Freigabe trägt im Repo eine Marke mit drei Zahlen: die Fassung «1.1»
heisst ``v1.1.0``, «1.0.1» heisst ``v1.0.1`` (:func:`marke`,
:func:`aus_marke`). Eine solche Marke löst auf GitHub den Ablauf
«Freigabe» aus (``.github/workflows/freigabe.yml``); er prüft, dass sie
zur Nummer hier passt. Wie man freigibt, steht im Notizbuch,
``Notizen/Arbeitsweise.md``, «Fassung freigeben».

WAS NEU IST:
Je Fassung eine Datei ``fassungen/<Nummer>.md`` (:data:`ORDNER`), in vier
Sprachen: auf GitHub steht sie wörtlich als Text der Freigabe, die Seite
zeigt den Abschnitt ihrer Sprache. Ihre Form ist darum streng
(:func:`neu_lesen`).

DER TEXT DER FREIGABE:
Auf GitHub steht unter der Datei, nach einer Linie (:data:`TRENNER`), wie
man installiert. Geschrieben wird er mit :func:`freigabetext`, gelesen
mit :func:`neu_der_freigabe` -- das Programm liest so, was eine neue
Fassung bringt, bevor es sie holt. Bis 2026-12-11 las es den ganzen Text,
verwarf ihn an der Linie und zeigte nichts; gefunden beim ersten Update
gegen GitHub selbst, von 1.0 auf 1.1.
"""

from __future__ import annotations

import re
import unicodedata
from pathlib import Path
from typing import Dict, List, Tuple

#: Die zuletzt freigegebene Fassung.
FASSUNG = "1.1.1"

#: Wo das Werkzeug liegt, und seine Freigaben mit allem zum Herunterladen.
REPO = "https://github.com/graphoflife/OpenCivilToolkitSIA"
FREIGABEN = f"{REPO}/releases"

#: Was jede Fassung neu bringt: ``fassungen/1.1.md`` und so fort.
ORDNER = Path(__file__).resolve().parents[1] / "fassungen"

#: Die Sprachen, je in ihren eigenen Worten, in der Reihenfolge der Abschnitte
#: von «Was ist neu». Mit dem Gerüst der Sprachen (Plan vom 2026-12-04,
#: Schritt 6) zieht die Liste dorthin.
SPRACHEN = {"de": "Deutsch", "en": "English", "fr": "Français", "it": "Italiano"}

_ZAHL = r"(0|[1-9][0-9]*)"
_NUMMER = re.compile(rf"{_ZAHL}\.{_ZAHL}(?:\.([1-9][0-9]*))?")
_MARKE = re.compile(rf"v{_ZAHL}\.{_ZAHL}\.{_ZAHL}")

#: Was GitHub in einem Satz anders zeigt als die Seite: Markdown und HTML,
#: Erwähnungen («@name»), Verweise («#12»), Formeln («$»), Zeichen wie
#: «&lt;» -- und «_» am Rand eines Wortes, das betont. Innerhalb eines
#: Zeichens wie «a_min» bleibt «_», wie es ist.
_MARKDOWN = re.compile(r"[\\`*~\[\]<>@#$&]|(?<!\w)_|_(?!\w)")

#: Was man nicht sieht: Steuer- und Formatzeichen, Trenner von Zeilen und Absätzen.
_UNSICHTBAR = ("Cc", "Cf", "Zl", "Zp")

#: Die Zeile im Text einer Freigabe, die «Was ist neu» von dem trennt, was
#: darunter steht (Dateikopf).
TRENNER = "---"


def zahlen(fassung: str) -> Tuple[int, int, int]:
    """«1.1» -> (1, 1, 0), «1.0.1» -> (1, 0, 1): so lassen sich zwei Fassungen vergleichen."""
    treffer = _NUMMER.fullmatch(fassung)
    if treffer is None:
        raise ValueError(f"«{fassung}» ist keine Nummer einer Fassung: erwartet sind zwei Zahlen "
                         "wie «1.1», für eine reine Korrektur drei wie «1.0.1».")
    gross, klein, korrektur = treffer.groups()
    return int(gross), int(klein), int(korrektur or 0)


def marke(fassung: str) -> str:
    """Die Marke einer Freigabe im Repo: «1.1» -> ``v1.1.0``."""
    return "v{}.{}.{}".format(*zahlen(fassung))


def aus_marke(name: str) -> str:
    """Die Fassung zu einer Marke: ``v1.1.0`` -> «1.1», ``v1.0.1`` -> «1.0.1»."""
    treffer = _MARKE.fullmatch(name)
    if treffer is None:
        raise ValueError(f"«{name}» ist keine Marke einer Freigabe: erwartet ist «v» und drei "
                         "Zahlen, etwa «v1.1.0».")
    gross, klein, korrektur = treffer.groups()
    return f"{gross}.{klein}" if korrektur == "0" else f"{gross}.{klein}.{korrektur}"


def neu_datei(fassung: str) -> Path:
    """Die Datei, die sagt, was eine Fassung neu bringt."""
    zahlen(fassung)
    return ORDNER / f"{fassung}.md"


def neu_lesen(text: str) -> Dict[str, Tuple[str, ...]]:
    """
    Was eine Fassung neu bringt, aus ihrer Datei: Sprache -> Sätze.

    Je Sprache ein Abschnitt, «## Deutsch», «## English», «## Français»,
    «## Italiano», in dieser Reihenfolge (:data:`SPRACHEN`); darin je Satz
    eine Zeile «- …», mindestens eine. Ein Satz bleibt auf seiner Zeile:
    GitHub machte aus einem Umbruch darin einen Umbruch im Text. Und er ist
    reiner Text: was GitHub als Markdown deutet (:data:`_MARKDOWN`), stünde
    dort anders als auf der Seite. Leere Zeilen zählen nicht. Alles andere
    bricht ab, mit der Zeile, an der es liegt -- was hier nicht aufgeht,
    käme verstümmelt an.
    """
    erwartet = list(SPRACHEN.items())
    abschnitte: Dict[str, List[str]] = {}
    for nummer, zeile in enumerate(text.split("\n"), 1):
        zeile = zeile.rstrip()
        if not zeile:
            continue
        unsichtbar = [z for z in zeile if unicodedata.category(z) in _UNSICHTBAR]
        if unsichtbar:
            raise ValueError(f"Zeile {nummer}: ein unsichtbares Zeichen, U+{ord(unsichtbar[0]):04X}.")
        if zeile.startswith("## "):
            if len(abschnitte) == len(erwartet):
                raise ValueError(f"Zeile {nummer}: nach «## {erwartet[-1][1]}» kommt kein "
                                 f"Abschnitt mehr, da steht «{zeile}».")
            sprache, name = erwartet[len(abschnitte)]
            if zeile[3:].strip() != name:
                raise ValueError(f"Zeile {nummer}: erwartet ist «## {name}», da steht «{zeile}».")
            abschnitte[sprache] = []
        elif zeile.startswith("- ") and zeile[2:].strip():
            if not abschnitte:
                raise ValueError(f"Zeile {nummer}: ein Satz vor dem ersten Abschnitt "
                                 f"«## {erwartet[0][1]}».")
            satz = zeile[2:].strip()
            if "--" in satz:
                raise ValueError(f"Zeile {nummer}: «--» statt des Gedankenstrichs «–».")
            markdown = _MARKDOWN.search(satz)
            if markdown:
                raise ValueError(f"Zeile {nummer}: «{markdown.group()}» zeigt GitHub anders als "
                                 "die Seite – hier steht reiner Text.")
            abschnitte[list(abschnitte)[-1]].append(satz)
        else:
            raise ValueError(f"Zeile {nummer}: weder ein Abschnitt «## …» noch ein Satz «- …», "
                             f"da steht «{zeile}».")
    for sprache, name in erwartet:
        if sprache not in abschnitte:
            raise ValueError(f"Der Abschnitt «## {name}» fehlt.")
        if not abschnitte[sprache]:
            raise ValueError(f"Im Abschnitt «## {name}» steht kein Satz.")
    return {sprache: tuple(saetze) for sprache, saetze in abschnitte.items()}


def neu_text(fassung: str) -> str:
    """
    Die Datei aus :func:`neu_datei` als Text, so wie sie oben im Text der
    Freigabe auf GitHub steht (:func:`freigabetext`) -- geprüft mit
    :func:`neu_lesen`. Ein BOM am Anfang, das manche Editoren schreiben,
    fällt weg.
    """
    datei = neu_datei(fassung)
    name = datei.relative_to(ORDNER.parent).as_posix()
    try:
        text = datei.read_text(encoding="utf-8-sig")
    except FileNotFoundError:
        raise ValueError(f"Für die Fassung {fassung} fehlt, was sie neu bringt: {name}.") from None
    try:
        neu_lesen(text)
    except ValueError as fehler:
        raise ValueError(f"{name}: {fehler}") from None
    return text


def neu(fassung: str) -> Dict[str, Tuple[str, ...]]:
    """Was die Fassung neu bringt, je Sprache -- aus :func:`neu_text`."""
    return neu_lesen(neu_text(fassung))


def freigabetext(neu: str, darunter: str) -> str:
    """
    Der Text einer Freigabe auf GitHub: ``neu``, was die Fassung neu bringt
    (:func:`neu_text`), wörtlich, darunter nach :data:`TRENNER` ``darunter``.
    """
    return neu.rstrip("\n") + f"\n\n{TRENNER}\n\n" + darunter


def neu_der_freigabe(text: str) -> Dict[str, Tuple[str, ...]]:
    """
    Was eine Freigabe neu bringt, aus ihrem Text auf GitHub
    (:func:`freigabetext`): was über :data:`TRENNER` steht, gelesen mit
    :func:`neu_lesen`. Ein Text ohne die Linie gilt ganz.
    """
    zeilen = text.split("\n")
    ende = next((i for i, zeile in enumerate(zeilen) if zeile.strip() == TRENNER), len(zeilen))
    return neu_lesen("\n".join(zeilen[:ende]))
