"""
opencivil/programm/paketordner.py -- wie das Paket des Programms aufgebaut ist.

VERANTWORTUNG:
Der Ordner, den ``werkzeug/paket.py`` packt und ein Benutzer auspackt, von
hier aus gelesen::

    OpenCivil/
      start.py                   was die Starter aufrufen (:data:`START`): waehlt die Fassung
      OpenCivil, opencivil-mcp   die Starter unter Linux und macOS (:data:`STARTER`, :data:`MCP_STARTER`)
      OpenCivil.command          ... auf dem Mac der fuer den Doppelklick im Finder
      OpenCivil.cmd, opencivil-mcp.cmd   ... unter Windows
      OpenCivil.svg              das Zeichen im Menue -- .ico unter Windows, .icns auf dem Mac (:data:`ZEICHEN`)
      paket.json                 was das Paket mitbringt (:data:`MITGEBRACHT`)
      python/                    das Python des Pakets (:data:`PYTHON`)
      pyodide/                   Pyodide, fuer die App «Python» im Browser
      programm/
        1.0/                     je Fassung das Programm: opencivil/, web/ ...
          fassung.json           was diese Fassung braucht (:data:`BRAUCHT`)
        1.2/                     ... eine geholte
        aktuell                  welche startet (:data:`AKTUELL`)
        .sperre-1.2              wer sie laufen laesst, sperrt das (:func:`sperrdatei`)
        .laden-1.3.zip, .neu-1.3, .weg-1.0   was ein Abbruch halb liegen liess (:data:`HALB`)

Python und Pyodide kommen nur mit dem ganzen Paket, ein Update bringt nur
eine Fassung des Programms (Benutzer, 2026-12-04): knapp 7 statt 20 MB. Was
eine Fassung braucht, steht in ihrem ``fassung.json``; was das Paket
mitbringt, in ``paket.json`` daneben -- passt beides nicht, braucht es das
ganze Paket neu. Das Programm ist auf jedem System dasselbe.

WELCHE FASSUNG STARTET:
die in ``programm/aktuell``, sonst die neueste (:func:`aktuelle`). Das
entscheidet ``start.py``, bevor es eine Fassung startet -- es liegt
ausserhalb jeder Fassung und kommt nur mit dem ganzen Paket. Seine Regel
steht darum zweimal, dort und hier, und ``tests/test_paketordner.py`` haelt
beide gleich: was hier steht, muss jedes ``start.py`` verstehen, das schon
ausgepackt irgendwo liegt.

WAS LAEUFT:
``start.py`` haelt, solange eine Fassung laeuft, eine geteilte Sperre auf
ihre Sperrdatei (:func:`sperrdatei`; wie unter Windows, sagt
:mod:`~opencivil.programm.sperre`). Geloescht wird eine Fassung nur mit
:func:`weglegen`, und nur, wenn niemand sie haelt: ein Prozess, der laeuft,
laedt seine Module erst, wenn er sie braucht, und faende sie sonst nicht
mehr -- Claude Desktop haelt den Zugang fuer MCP tagelang offen. Die
Sperrdatei liegt neben der Fassung und nicht in ihr: unter Windows liesse
sich ein Ordner nicht umbenennen, in dem eine Datei offen ist.
"""

from __future__ import annotations

import os
import shutil
import time
from pathlib import Path, PurePath
from typing import List, Optional

from opencivil import fassung
from opencivil.programm import system
from opencivil.programm.sperre import sperren

#: Was eine Freigabe zum Holen hat: das Programm als Zip -- das Update -- und
#: die Pruefsummen daneben. Im Zip wie im Paket liegt alles in :data:`OBEN`.
ZIP = "OpenCivil-Programm.zip"
SUMMEN = "SHA256SUMS"
OBEN = "OpenCivil"

#: Was jedes Paket hat und die Starter aufrufen; daran erkennt das Programm sein Paket.
START = "start.py"

#: Die Starter unter Linux und macOS: das Programm und der Zugang fuer MCP.
#: Unter Windows startet das Programm aus dem Menue und fuer Claude sein
#: Python selbst (:func:`aufruf`); die Starter dort sind fuer den Doppelklick.
STARTER = "OpenCivil"
MCP_STARTER = "opencivil-mcp"

#: Je System das Zeichen fuer das Menue, in dem Format, das das Menue liest.
ZEICHEN = {system.LINUX: "OpenCivil.svg", system.WINDOWS: "OpenCivil.ico",
           system.MAC: "OpenCivil.icns"}

#: Je System, wo im Paket das Python liegt -- unter Windows dazu das ohne Konsole.
PYTHON = {system.LINUX: "python/bin/python3", system.WINDOWS: "python/python.exe",
          system.MAC: "python/bin/python3"}
PYTHON_OHNE_KONSOLE = "python/pythonw.exe"

#: Der Ordner der Fassungen.
PROGRAMM = "programm"

#: Die Datei unter :data:`PROGRAMM`, die sagt, welche Fassung startet.
AKTUELL = "aktuell"

#: Die Vorsilbe der Sperrdatei einer Fassung (:func:`sperrdatei`). Auch
#: ``start.py`` schreibt sie; ``tests/test_paketordner.py`` haelt beide gleich.
SPERRE = ".sperre-"

#: Vor der Nummer einer Fassung, was unter :data:`PROGRAMM` nur eine Weile
#: liegt: ein Zip, das geladen wird, eine Fassung, die ausgepackt wird, und
#: eine, die eben weggeht (:func:`weglegen`). Was ein Abbruch davon liegen
#: liess, raeumt weg, wer die naechste Fassung holt
#: (:mod:`~opencivil.programm.aktualisieren`) -- auch was eine aeltere
#: Fassung liegen liess: die Namen bleiben darum, wie sie sind.
LADEN, NEU, WEG = ".laden-", ".neu-", ".weg-"
HALB = (LADEN, NEU, WEG)

#: Was das Paket mitbringt -- ``{"system", "python", "pyodide"}`` --, und was
#: eine Fassung braucht -- ``{"fassung", "datenfassung", "python", "pyodide"}``.
#: ``python`` ist beim Paket die ganze Nummer, bei der Fassung die
#: Hauptfassung, etwa «3.14»; ``pyodide`` die Marke des Ordners
#: (:func:`opencivil.web.bruecke.fremdmarke`).
MITGEBRACHT = "paket.json"
BRAUCHT = "fassung.json"

#: Wo Pyodide im Paket liegt, und unter welcher Adresse die Seite es sucht.
PYODIDE = "pyodide"
PYODIDE_ADRESSE = "web/vendor/pyodide"

#: Der Ordner mit ``opencivil/`` -- im Repo das Repo, im Paket eine Fassung.
CODE = Path(__file__).resolve().parents[2]

#: So lange versucht es unter Windows, einen Ordner umzubenennen, den ein
#: Virenscanner eben liest, in Sekunden.
UMBENENNEN_S = 10.0


def paket(code: Path = CODE) -> Optional[Path]:
    """
    Der Ordner des Pakets, aus dem das Programm laeuft -- ``None`` aus dem
    Quellcode. Im Paket ist der Code eine Fassung unter :data:`PROGRAMM`,
    und neben diesem liegt :data:`START`.
    """
    ordner = code.parent.parent
    if (_nummer(code.name) is not None and code.parent.name == PROGRAMM
            and (ordner / START).is_file()):
        return ordner
    return None


def aufruf(paket: PurePath, modul: str, python: str) -> List[str]:
    """
    Wie die Starter ``modul`` aus dem Paket in ``paket`` starten: mit dem
    Python unter ``python`` (:data:`PYTHON`, :data:`PYTHON_OHNE_KONSOLE`),
    abgeschirmt, und :data:`START`. Unter Windows startet so das Menue das
    Programm und Claude den Zugang fuer MCP.
    """
    return [str(paket.joinpath(*python.split("/"))), "-I", "-X", "utf8", str(paket / START), modul]


def fassungen(paket: Path) -> List[str]:
    """Die Fassungen, die im Paket liegen, von der aeltesten bis zur neuesten."""
    try:
        namen = [p.name for p in (paket / PROGRAMM).iterdir()
                 if _nummer(p.name) is not None and (p / "opencivil").is_dir()]
    except OSError:
        return []
    return sorted(namen, key=_nummer)


def aktuelle(paket: Path) -> Optional[str]:
    """
    Die Fassung, die startet: die in :data:`AKTUELL`, wenn es sie gibt,
    sonst die neueste -- ``None``, wo keine liegt. Dieselbe Regel wie in
    ``start.py``.
    """
    vorhanden = fassungen(paket)
    try:
        genannt = (paket / PROGRAMM / AKTUELL).read_text(encoding="utf-8").strip()
    except (OSError, UnicodeDecodeError):
        genannt = ""
    if genannt in vorhanden:
        return genannt
    return vorhanden[-1] if vorhanden else None


def sperrdatei(ordner: Path) -> Path:
    """Die Datei, die ``start.py`` gesperrt haelt, solange die Fassung in ``ordner`` laeuft."""
    return ordner.with_name(SPERRE + ordner.name)


def weglegen(ordner: Path) -> bool:
    """
    Loescht die Fassung in ``ordner`` -- nur, wenn kein Prozess sie laufen
    laesst, also niemand die geteilte Sperre von ``start.py`` haelt. Unter
    der eigenen bekommt sie zuerst einen Namen, der keine Fassung ist: ein
    ``start.py``, das eben nach ihr greift, findet sie danach nicht mehr
    und waehlt neu. Gibt zurueck, ob sie weg ist.
    """
    if not ordner.is_dir():
        return False
    sperre = sperren(sperrdatei(ordner))
    if sperre is None:              # sie laeuft
        return False
    weg = ordner.with_name(WEG + ordner.name)
    try:
        with sperre:
            shutil.rmtree(weg, ignore_errors=True)      # was ein Abbruch liegen liess
            umbenennen(ordner, weg)
    except OSError:
        return False
    try:
        sperrdatei(ordner).unlink(missing_ok=True)
    except OSError:                 # unter Windows: eben greift ein start.py danach
        pass
    shutil.rmtree(weg, ignore_errors=True)
    return True


def umbenennen(alt: Path, neu: Path) -> None:
    """
    Benennt ``alt`` in ``neu`` um. Unter Windows haelt ein Virenscanner
    eine Datei, die eben erst entstanden ist, oft noch einen Augenblick
    offen, und solange geht es nicht: dort versucht es es
    :data:`UMBENENNEN_S` lang.
    """
    frist = time.monotonic() + UMBENENNEN_S
    while True:
        try:
            os.rename(alt, neu)
            return
        except PermissionError:
            if os.name != "nt" or time.monotonic() > frist:
                raise
        time.sleep(0.2)


def _nummer(name: str) -> Optional[tuple]:
    """Die Zahlen einer Fassung, wenn ``name`` eine ist -- sonst ``None``."""
    try:
        return fassung.zahlen(name)
    except ValueError:
        return None
