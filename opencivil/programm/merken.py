"""
opencivil/programm/merken.py -- kleine JSON-Dateien, die sich das Programm merkt.

VERANTWORTUNG:
Die Einstellungen des Programms (``einstellungen.json``, ob es beim ersten
Start gefragt hat und wie Updates kommen), was es ueber seine Updates weiss
(``aktualisierung.json``) und was ein Paket ueber sich sagt
(:mod:`~opencivil.programm.paketordner`) sind je ein JSON-Objekt. Gelesen
wird es nachsichtig -- fehlt die Datei oder steht darin nichts Lesbares,
ist es leer --, ergaenzt mit :func:`ergaenzen`: was schon dasteht, bleibt.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

from opencivil.projekt.datei import schreiben


def lesen(pfad: Path) -> Dict[str, Any]:
    """Das Objekt in ``pfad`` -- leer, wo die Datei fehlt oder kein JSON-Objekt enthaelt."""
    try:
        daten = json.loads(Path(pfad).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return daten if isinstance(daten, dict) else {}


def ergaenzen(pfad: Path, **werte: Any) -> None:
    """Schreibt ``werte`` in das Objekt in ``pfad``; was sonst darin steht, bleibt."""
    schreiben(Path(pfad), als_text({**lesen(pfad), **werte}))


def als_text(daten: Dict[str, Any]) -> str:
    """Wie das Programm ein Objekt schreibt: eingerueckt, Umlaute, wie sie sind."""
    return json.dumps(daten, indent=2, ensure_ascii=False) + "\n"
