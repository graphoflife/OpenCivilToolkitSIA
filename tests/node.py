"""
tests/node.py -- ein Programm in node, fuer die Tests der Seite.

Ein Test bettet sein Modul der Seite als ``data:``-Adresse in das Programm
ein, ohne Kopie der Seite. Das Programm kommt als Datei zu node und nicht
auf die Befehlszeile: Windows nimmt dort hoechstens 32767 Zeichen, und
``zustand.js`` allein ist eingebettet laenger. Bis 2026-12-11 stand es mit
``-e`` auf der Zeile, und unter Windows brach der Test ab.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Any, Optional

#: node, wo es ihn gibt -- ohne wird uebersprungen.
NODE = shutil.which("node")


def ausfuehren(programm: str, eingabe: Optional[str] = None, timeout: float = 60) -> Any:
    """
    Fuehrt ``programm`` als Modul in node aus, mit ``eingabe`` auf stdin, und
    gibt zurueck, was es als JSON schreibt. Was scheitert, sagt ein
    :class:`AssertionError` mit der Meldung von node.
    """
    with tempfile.TemporaryDirectory() as ordner:
        datei = Path(ordner) / "programm.mjs"
        datei.write_text(programm, encoding="utf-8")
        lauf = subprocess.run([NODE, str(datei)], input=eingabe, capture_output=True, text=True,
                              timeout=timeout)
    if lauf.returncode:
        raise AssertionError(lauf.stderr)
    return json.loads(lauf.stdout)
