"""
start.py -- startet ein Modul von OpenCivilToolkitSIA aus diesem Ordner.

    python/bin/python3 -I -X utf8 start.py opencivil.programm   # das Programm
    python/bin/python3 -I -X utf8 start.py opencivil.mcp        # der Zugang für MCP

So rufen es die Starter daneben auf. Mit ``-I`` kommt nichts von aussen ins
Programm: kein PYTHONPATH, keine Pakete des Benutzers und nicht der Ordner,
in dem es startet. Gefunden wird nur die Fassung des Programms, die gilt:
die in ``programm/aktuell``, sonst die neueste unter ``programm/``.
Solange sie läuft, hält es eine geteilte Sperre auf ihren Ordner -- ein
Update löscht keine Fassung, die noch läuft.

Diese Datei kommt nur mit dem ganzen Paket, nie mit einem Update: was sie
hier liest, muss jede spätere Fassung so hinlegen
(opencivil/programm/paketordner.py, wo ihre Regel noch einmal steht).
"""

import fcntl
import os
import re
import runpy
import sys
from pathlib import Path

PROGRAMM = Path(__file__).resolve().parent / "programm"

#: Wie eine Fassung heisst: «1.0», «1.2», eine Korrektur «1.0.1».
NUMMER = re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)(?:\.([1-9][0-9]*))?")


def zahlen(name):
    treffer = NUMMER.fullmatch(name)
    return tuple(int(z or 0) for z in treffer.groups()) if treffer else None


def gewaehlt():
    """Die Fassung, die startet: die in ``programm/aktuell``, wenn es sie gibt, sonst die neueste."""
    try:
        vorhanden = sorted((p.name for p in PROGRAMM.iterdir()
                            if zahlen(p.name) and (p / "opencivil").is_dir()), key=zahlen)
    except OSError:
        vorhanden = []
    try:
        genannt = (PROGRAMM / "aktuell").read_text(encoding="utf-8").strip()
    except (OSError, UnicodeDecodeError):
        genannt = ""
    if genannt in vorhanden:
        return genannt
    if not vorhanden:
        raise SystemExit(f"Im Paket fehlt das Programm: unter {PROGRAMM} liegt keine Fassung.")
    return vorhanden[-1]


if __name__ == "__main__":
    for _ in range(3):
        ordner = PROGRAMM / gewaehlt()
        try:
            sperre = os.open(ordner, os.O_RDONLY | os.O_DIRECTORY)
        except FileNotFoundError:
            continue
        fcntl.flock(sperre, fcntl.LOCK_SH)
        # Wer eine Fassung löscht, sperrt sie vorher und legt sie weg: ist sie
        # inzwischen weg, gilt eine andere.
        if (ordner / "opencivil").is_dir():
            break
        os.close(sperre)
    else:
        raise SystemExit(f"Keine Fassung unter {PROGRAMM} lässt sich starten.")
    sys.path.insert(0, str(ordner))
    runpy.run_module(sys.argv.pop(1), run_name="__main__", alter_sys=True)
