"""
werkzeug/sprache_eintragen.py -- Übersetzungen stapelweise in die Tafeln.

Ein Stapel ist eine JSON-Datei: je deutsche Vorlage ihre Übersetzungen,
``{"Die Platte ist zu dünn.": {"en": "…", "fr": "…", "it": "…"}}``. Was
die Prüfung besteht (``werkzeug/sprachquellen.py``, ``pruefen``: eine
Vorlage des Werkzeugs, dieselben Felder, Formen der Sprache, ihre Schrift,
jeder Fachbegriff über das Lexikon), kommt in den Teil des Gebiets der
Vorlage; was nicht, nennt das Werkzeug mit Grund und lässt es weg. Eine
Übersetzung, die es schon gibt, bleibt::

    python3 werkzeug/sprache_eintragen.py stapel.json          # trägt ein
    python3 werkzeug/sprache_eintragen.py --offen projekt      # ein Stapel zum Übersetzen
    python3 werkzeug/sprache_eintragen.py --gebiete            # je Gebiet, was offen ist

``--offen`` gibt die Vorlagen eines Gebiets ohne Übersetzung in einer der
Sprachen als Stapel aus, je mit ihren Orten und der Zeile dort als
Zusammenhang; ``--anzahl`` begrenzt ihn.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Dict, List, Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sprachquellen  # noqa: E402 -- setzt auch den Pfad zum Repo

from opencivil.core.sprache import sprachmodul  # noqa: E402
from opencivil.core.sprache.teile import neu_laden  # noqa: E402
from opencivil.core.sprache.text import _saetze  # noqa: E402

UEBERSETZT = sprachquellen.UEBERSETZT


def offen() -> Dict[str, List[str]]:
    """Je Gebiet die Vorlagen, denen in einer Sprache die Übersetzung fehlt."""
    da = {s: sprachmodul(s).SAETZE for s in UEBERSETZT}
    je: Dict[str, List[str]] = {}
    for vorlage in sorted(sprachquellen.vorlagen()):
        if any(vorlage not in da[s] for s in UEBERSETZT):
            je.setdefault(sprachquellen.gebiet_von(vorlage), []).append(vorlage)
    return je


def _zeile(ort: sprachquellen.Ort) -> str:
    zeilen = (sprachquellen.WURZEL / ort.datei).read_text(encoding="utf-8").splitlines()
    return zeilen[ort.zeile - 1].strip() if ort.zeile <= len(zeilen) else ""


def stapel(gebiet: str, anzahl: Optional[int] = None) -> Dict[str, Dict[str, object]]:
    """Ein Stapel zum Übersetzen: je offene Vorlage des Gebiets ihre Orte und ihr Zusammenhang."""
    vorlagen = offen().get(gebiet, [])[:anzahl]
    orte = sprachquellen.orte()
    return {v: {"wo": [str(o) for o in orte[v]], "zeile": _zeile(orte[v][0]),
                **{s: "" for s in UEBERSETZT}} for v in vorlagen}


def eintragen(gelesen: Dict[str, Dict[str, str]]) -> List[str]:
    """
    Trägt ein, was die Prüfung besteht. Gibt zurück, was weggelassen wurde,
    je Satz mit Grund -- leer, wenn alles kam.
    """
    weggelassen: List[str] = []
    for sprache in UEBERSETZT:
        da = sprachmodul(sprache).SAETZE
        neu: Dict[str, str] = {}
        for deutsch, je in gelesen.items():
            uebersetzt = (je or {}).get(sprache, "")
            if not uebersetzt or deutsch in da:
                continue
            gruende = sprachquellen.pruefen(sprache, deutsch, uebersetzt)
            if gruende:
                weggelassen.append(f"{sprache}: «{deutsch}» – {'; '.join(gruende)}")
            else:
                neu[deutsch] = uebersetzt
        if neu:
            for gebiet, zahl in sprachquellen.eintragen(sprache, neu).items():
                print(f"{sprache}: {zahl} in «{gebiet}»")
    for sprache in UEBERSETZT:
        neu_laden(sprachmodul(sprache).__name__)
    _saetze.cache_clear()
    return weggelassen


def main(argumente: Optional[List[str]] = None) -> int:
    teile = argparse.ArgumentParser(description=__doc__.split("\n\n")[1])
    teile.add_argument("stapel", nargs="?", help="die JSON-Datei mit den Übersetzungen")
    teile.add_argument("--offen", metavar="GEBIET", help="einen Stapel zum Übersetzen ausgeben")
    teile.add_argument("--anzahl", type=int, help="höchstens so viele Vorlagen im Stapel")
    teile.add_argument("--gebiete", action="store_true", help="je Gebiet, was offen ist")
    a = teile.parse_args(argumente)
    if a.gebiete:
        je = offen()
        for gebiet, vorlagen in sorted(je.items(), key=lambda kv: (-len(kv[1]), kv[0])):
            print(f"{len(vorlagen):5d}  {gebiet}")
        print(f"{sum(len(v) for v in je.values()):5d}  in {len(je)} Gebieten")
        return 0
    if a.offen:
        json.dump(stapel(a.offen, a.anzahl), sys.stdout, ensure_ascii=False, indent=1)
        print()
        return 0
    if not a.stapel:
        teile.error("ein Stapel, --offen oder --gebiete")
    weggelassen = eintragen(json.loads(Path(a.stapel).read_text(encoding="utf-8")))
    for satz in weggelassen:
        print(f"Weggelassen: {satz}")
    return 1 if weggelassen else 0


if __name__ == "__main__":
    sys.exit(main())
