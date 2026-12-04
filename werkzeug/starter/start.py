"""
start.py -- startet ein Modul von OpenCivilToolkitSIA aus diesem Ordner.

    python/bin/python3 -I -X utf8 start.py opencivil.programm   # das Programm
    python/bin/python3 -I -X utf8 start.py opencivil.mcp        # der Zugang für MCP

So rufen es die Starter daneben auf, unter Windows mit python\\python.exe
oder, ohne Konsole, mit python\\pythonw.exe. Mit ``-I`` kommt nichts von
aussen ins Programm: kein PYTHONPATH, keine Pakete des Benutzers und nicht
der Ordner, in dem es startet. Gefunden wird nur die Fassung des Programms,
die gilt: die in ``programm/aktuell``, sonst die neueste unter
``programm/``. Solange sie läuft, hält es eine geteilte Sperre auf
``programm/.sperre-<Fassung>`` -- ein Update löscht keine Fassung, die
noch läuft.

Diese Datei kommt nur mit dem ganzen Paket, nie mit einem Update: was sie
hier liest und wie sie sperrt, muss jede spätere Fassung so hinlegen und
achten (opencivil/programm/paketordner.py und sperre.py, wo ihre Regeln
noch einmal stehen).
"""

import os
import re
import runpy
import sys
import time
from pathlib import Path

PROGRAMM = Path(__file__).resolve().parent / "programm"

#: Wie eine Fassung heisst: «1.0», «1.2», eine Korrektur «1.0.1».
NUMMER = re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)(?:\.([1-9][0-9]*))?")

#: Unter Windows: wie viele Bytes der Sperre es gibt. Wer eine Fassung
#: laufen lässt, hält eines davon, wer sie weglegt, alle.
SPANNE = 1 << 30

#: So lange wartet es, während eine Fassung weggelegt wird, in Sekunden.
WARTEN_S = 30.0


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


def halten(name):
    """
    Hält die Fassung ``name``, bis der Prozess endet: eine geteilte Sperre
    auf ``programm/.sperre-<name>``. Gibt die offene Datei zurück -- ``None``,
    wo sie sich nicht anlegen lässt, etwa in einem Ordner nur zum Lesen:
    dann holt dort auch kein Update etwas.
    """
    try:
        datei = os.open(PROGRAMM / f".sperre-{name}", os.O_RDWR | os.O_CREAT, 0o644)
    except OSError:
        return None
    if os.name != "nt":
        import fcntl
        fcntl.flock(datei, fcntl.LOCK_SH)
        return datei
    # Windows sperrt nur Bytes, und jede Sperre gilt für einen allein: jeder
    # Prozess hält ein eigenes Byte; wer weglegt, hält kurz alle.
    import msvcrt
    frist = time.monotonic() + WARTEN_S
    while True:
        for versuch in range(8):
            os.lseek(datei, (os.getpid() * 8 + versuch) % SPANNE, os.SEEK_SET)
            try:
                msvcrt.locking(datei, msvcrt.LK_NBLCK, 1)
                return datei
            except OSError:
                pass
        if time.monotonic() > frist:
            raise SystemExit(f"Fassung {name} lässt sich nicht halten – das Programm neu starten.")
        time.sleep(0.05)


if __name__ == "__main__":
    for _ in range(3):
        name = gewaehlt()
        sperre = halten(name)
        # Wer eine Fassung löscht, sperrt sie vorher und legt sie weg: ist sie
        # inzwischen weg, gilt eine andere.
        if (PROGRAMM / name / "opencivil").is_dir():
            break
        if sperre is not None:
            os.close(sperre)
    else:
        raise SystemExit(f"Keine Fassung unter {PROGRAMM} lässt sich starten.")
    sys.path.insert(0, str(PROGRAMM / name))
    runpy.run_module(sys.argv.pop(1), run_name="__main__", alter_sys=True)
