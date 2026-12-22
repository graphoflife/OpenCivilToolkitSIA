"""
werkzeug/werteabdruck.py -- jede Zahl der Prüfprojekte, auf die letzte Stelle.

Die Schnappschüsse (``tests/test_schnappschuss.py``) vergleichen den Bericht
als Text, also gerundet. Ein Umbau, der verspricht, keine Zahl zu ändern,
soll das auf die letzte Stelle belegen. Hier wird darum für die beiden
Prüfprojekte jeder Wert und jedes Urteil der Berichtsziele abgelegt, dazu die
ganze Antwort des Dienstes «rechnen» -- mit den Linien und Bildern, die der
Bericht nicht zeigt -- und der Katalog. Ebenso für jedes Projekt im Archiv
der Datenfassungen (``tests/datenfassungen/archiv/``), geöffnet wie eine
Datei: so belegt ein neuer Übergang, dass er keine Zahl einer alten Datei
umdeutet. Ein zweiter Lauf sagt, was sich bewegt hat::

    python3 werkzeug/werteabdruck.py --schreiben     # vor dem Umbau
    python3 werkzeug/werteabdruck.py --vergleichen   # danach
    python3 werkzeug/werteabdruck.py --vergleichen beispiel   # nur ein Projekt

Die Dateien rechnen gleichzeitig, auf :data:`KERNE` Prozesse verteilt:
nacheinander brauchte ein Lauf am 2026-12-22 über fünf Minuten.

Abgelegt wird unter ``ausgabe/werteabdruck/``; der Ordner gehört nicht ins
Repo. Gleitkommazahlen schreibt ``json`` umkehrbar genau. Verglichen wird
genau, nicht mit Toleranz: «keine Zahl ändert sich» heisst bis aufs letzte
Bit.
"""

from __future__ import annotations

import argparse
import json
import math
import multiprocessing
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from pathlib import Path
from typing import Any, Callable, Dict, Iterator, List, Sequence, Tuple

WURZEL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WURZEL))

ORDNER = WURZEL / "ausgabe" / "werteabdruck"

#: Dateien jeder Datenfassung, je in ihrem Ordner <n>/ -- siehe tests/test_datenfassungen.py.
ARCHIV = WURZEL / "tests" / "datenfassungen" / "archiv"

#: So viele Abweichungen stehen je Datei da; die Zahl aller kommt dazu.
ZEIGEN = 30

#: So viele Prozesse rechnen zugleich -- ein Kern bleibt für alles andere.
KERNE = max(1, (os.cpu_count() or 1) - 1)


#: Neben den Projekten: die Antwort des Dienstes «katalog».
KATALOG = "katalog"


@lru_cache(maxsize=1)
def _projekte() -> Dict[str, Any]:
    """
    Dieselben Projekte wie der Schnappschuss, dazu die des Archivs: je Datei
    jedes Projekt, «archiv-0-mappe-2026-11-26-1» das erste der Datei
    ``0/mappe-2026-11-26.json``.
    """
    from opencivil.projekt import Mappe, Projekt

    projekte = {"beispiel": Projekt.beispiel(), "voll": Projekt.jeder_nachweis()}
    for datei in sorted(ARCHIV.glob("*/*.json")):
        mappe, _ = Mappe.oeffnen(json.loads(datei.read_text(encoding="utf-8")))
        for i, projekt in enumerate(mappe.projekte, 1):
            projekte[f"archiv-{datei.parent.name}-{datei.stem}-{i}"] = projekt
    return projekte


def _dienst(name: str, rumpf: dict) -> Any:
    """Die Antwort eines Dienstes, so wie die Oberfläche sie liest."""
    from opencivil.web import dienst

    return json.loads(dienst.bearbeite_json(name, json.dumps(rumpf)))


def _wert(wert) -> dict:
    return {"si": wert.groesse.si, "symbol": wert.definition.symbol,
            "einheit": wert.definition.einheit.name}


def _abdruck(projekt) -> dict:
    """Werte und Urteile der Berichtsziele und die Antwort von «rechnen»."""
    aufbau = projekt.aufbauen()
    loesung = aufbau.werk.loese(*aufbau.berichtsziele())
    return {
        "werte": {wid: _wert(w) for wid, w in sorted(loesung.werte.items())},
        "urteile": [{
            "ziel": u.ziel, "fall": u.fall, "art": u.art, "erfuellt": u.erfuellt,
            "erfuellungsgrad": u.erfuellungsgrad.si,
            "einwirkung": _wert(u.einwirkung) if u.einwirkung else None,
            "widerstand": _wert(u.widerstand) if u.widerstand else None,
        } for u in loesung.urteile],
        "rechnen": _dienst("rechnen", {"projekt": projekt.als_dict()}),
    }


def _inhalt(name: str) -> Any:
    """Was unter ``name`` abgelegt und verglichen wird: ein Projekt oder der Katalog."""
    return _dienst("katalog", {}) if name == KATALOG else _abdruck(_projekte()[name])


def _je_datei(tu: Callable[[str], Any], namen: Sequence[str]) -> Iterator[Any]:
    """
    ``tu`` für jeden Namen, ohne ``namen`` für alle, gleichzeitig -- die
    Ergebnisse in fester Folge. Die Projekte sind schon geöffnet, wenn sich
    die Prozesse abzweigen: sie öffnen das Archiv nicht selbst.
    """
    alle = [*_projekte(), KATALOG]
    fremd = sorted(set(namen) - set(alle))
    if fremd:
        raise SystemExit(f"Unbekannt: {', '.join(fremd)}. Es gibt: {', '.join(alle)}")
    with ProcessPoolExecutor(KERNE, multiprocessing.get_context("fork")) as pool:
        yield from pool.map(tu, namen or alle)


def _unterschiede(alt: Any, neu: Any, pfad: str = "") -> Iterator[Tuple[str, Any, Any]]:
    """Jede Stelle, an der sich ``neu`` von ``alt`` unterscheidet, mit beiden Werten."""
    if isinstance(alt, dict) and isinstance(neu, dict):
        for schluessel in sorted(set(alt) | set(neu), key=str):
            unten = f"{pfad}/{schluessel}"
            if schluessel not in neu:
                yield unten, alt[schluessel], "(fehlt)"
            elif schluessel not in alt:
                yield unten, "(neu)", neu[schluessel]
            else:
                yield from _unterschiede(alt[schluessel], neu[schluessel], unten)
    elif isinstance(alt, list) and isinstance(neu, list):
        if len(alt) != len(neu):
            yield f"{pfad} (Länge)", len(alt), len(neu)
        for i, (a, n) in enumerate(zip(alt, neu)):
            yield from _unterschiede(a, n, f"{pfad}[{i}]")
    elif type(alt) is not type(neu) or alt != neu and not _beide_nan(alt, neu):
        yield pfad, alt, neu


def _beide_nan(alt: Any, neu: Any) -> bool:
    """NaN ist sich selbst nicht gleich -- im Abdruck steht es aber für denselben Wert."""
    return isinstance(alt, float) and math.isnan(alt) and math.isnan(neu)


def _kurz(wert: Any) -> str:
    text = json.dumps(wert, ensure_ascii=False)
    return text if len(text) <= 80 else text[:77] + "..."


def _schreiben(name: str) -> Path:
    pfad = ORDNER / f"{name}.json"
    pfad.write_text(json.dumps(_inhalt(name), ensure_ascii=False, indent=1, sort_keys=True),
                    encoding="utf-8")
    return pfad


def schreiben(namen: Sequence[str] = ()) -> None:
    ORDNER.mkdir(parents=True, exist_ok=True)
    for pfad in _je_datei(_schreiben, namen):
        print(f"geschrieben: {pfad}", flush=True)


def _vergleichen(name: str) -> Tuple[int, List[str]]:
    """Wie viele Stellen einer Datei abweichen, und was davon dasteht."""
    pfad = ORDNER / f"{name}.json"
    if not pfad.exists():
        return 1, [f"{pfad.name}: kein Abdruck da -- zuerst --schreiben."]
    alt = json.loads(pfad.read_text(encoding="utf-8"))
    neu = json.loads(json.dumps(_inhalt(name), ensure_ascii=False))
    liste: List[Tuple[str, Any, Any]] = list(_unterschiede(alt, neu))
    if not liste:
        return 0, [f"{pfad.name}: gleich"]
    zeilen = [f"{pfad.name}: {len(liste)} Abweichungen"]
    zeilen += [f"  {stelle}: {_kurz(a)} -> {_kurz(n)}" for stelle, a, n in liste[:ZEIGEN]]
    if len(liste) > ZEIGEN:
        zeilen.append(f"  ... und {len(liste) - ZEIGEN} weitere")
    return len(liste), zeilen


def vergleichen(namen: Sequence[str] = ()) -> int:
    """Gibt die Zahl der Abweichungen zurück -- null heisst: alles gleich."""
    gesamt = 0
    for anzahl, zeilen in _je_datei(_vergleichen, namen):
        gesamt += anzahl
        print("\n".join(zeilen), flush=True)
    return gesamt


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    wahl = parser.add_mutually_exclusive_group(required=True)
    wahl.add_argument("--schreiben", action="store_true", help="den Abdruck ablegen")
    wahl.add_argument("--vergleichen", action="store_true", help="gegen den Abdruck prüfen")
    parser.add_argument("namen", nargs="*", help="nur diese Projekte, sonst alle")
    argumente = parser.parse_args()
    if argumente.schreiben:
        schreiben(argumente.namen)
        return 0
    return 1 if vergleichen(argumente.namen) else 0


if __name__ == "__main__":
    raise SystemExit(main())
