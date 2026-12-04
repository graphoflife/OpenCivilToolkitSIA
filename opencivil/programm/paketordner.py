"""
opencivil/programm/paketordner.py -- wie das Paket des Programms aufgebaut ist.

VERANTWORTUNG:
Der Ordner, den ``werkzeug/paket.py`` packt und ein Benutzer auspackt, von
hier aus gelesen::

    OpenCivil/
      OpenCivil, opencivil-mcp   die Starter (:data:`STARTER`, :data:`MCP_STARTER`)
      start.py                   was sie aufrufen: waehlt die Fassung und startet sie
      OpenCivil.svg              das Zeichen im Menue (:data:`ZEICHEN`)
      paket.json                 was das Paket mitbringt (:data:`MITGEBRACHT`)
      python/                    das Python des Pakets
      pyodide/                   Pyodide, fuer die App «Python» im Browser
      programm/
        1.0/                     je Fassung das Programm: opencivil/, web/ ...
          fassung.json           was diese Fassung braucht (:data:`BRAUCHT`)
        1.2/                     ... eine geholte
        aktuell                  welche startet (:data:`AKTUELL`)

Python und Pyodide kommen nur mit dem ganzen Paket, ein Update bringt nur
eine Fassung des Programms (Benutzer, 2026-12-04): knapp 7 statt 20 MB. Was eine
Fassung braucht, steht in ihrem ``fassung.json``; was das Paket
mitbringt, in ``paket.json`` daneben -- passt beides nicht, braucht es das
ganze Paket neu.

WELCHE FASSUNG STARTET:
die in ``programm/aktuell``, sonst die neueste (:func:`aktuelle`). Das
entscheidet ``start.py``, bevor es eine Fassung startet -- es liegt
ausserhalb jeder Fassung und kommt nur mit dem ganzen Paket. Seine Regel
steht darum zweimal, dort und hier, und ``tests/test_paketordner.py`` haelt
beide gleich: was hier steht, muss jedes ``start.py`` verstehen, das schon
ausgepackt irgendwo liegt.

WAS LAEUFT:
``start.py`` haelt, solange eine Fassung laeuft, eine geteilte Sperre auf
ihren Ordner. Geloescht wird eine Fassung nur mit :func:`weglegen`, und nur,
wenn niemand sie haelt: ein Prozess, der laeuft, laedt seine Module erst,
wenn er sie braucht, und faende sie sonst nicht mehr -- Claude Desktop haelt
den Zugang fuer MCP tagelang offen.
"""

from __future__ import annotations

import fcntl
import os
import shutil
from pathlib import Path
from typing import List, Optional

from opencivil import fassung

#: Was eine Freigabe zum Holen hat: das Programm als Zip -- das Update -- und
#: die Pruefsummen daneben. Im Zip wie im Paket liegt alles in :data:`OBEN`.
ZIP = "OpenCivil-Programm.zip"
SUMMEN = "SHA256SUMS"
OBEN = "OpenCivil"

#: Die beiden Starter des Pakets, das Zeichen fuer das Menue und der Ordner der Fassungen.
STARTER = "OpenCivil"
MCP_STARTER = "opencivil-mcp"
ZEICHEN = "OpenCivil.svg"
PROGRAMM = "programm"

#: Die Datei unter :data:`PROGRAMM`, die sagt, welche Fassung startet.
AKTUELL = "aktuell"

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

#: Wie eine Fassung heisst, die noch keine Nummer hat: ein Paket von vor der
#: ersten Freigabe. Jede freigegebene ist neuer.
OHNE_NUMMER = "0.0"


def ordnername(nummer: Optional[str]) -> str:
    """Der Ordner einer Fassung unter :data:`PROGRAMM`: ihre Nummer, ohne eine :data:`OHNE_NUMMER`."""
    return nummer or OHNE_NUMMER


def paket(code: Path = CODE) -> Optional[Path]:
    """
    Der Ordner des Pakets, aus dem das Programm laeuft -- ``None`` aus dem
    Quellcode. Im Paket ist der Code eine Fassung unter :data:`PROGRAMM`,
    und neben diesem liegen die beiden Starter.
    """
    ordner = code.parent.parent
    if (_nummer(code.name) is not None and code.parent.name == PROGRAMM
            and all((ordner / s).is_file() for s in (STARTER, MCP_STARTER))):
        return ordner
    return None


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


def weglegen(ordner: Path) -> bool:
    """
    Loescht die Fassung in ``ordner`` -- nur, wenn kein Prozess sie laufen
    laesst, also niemand die geteilte Sperre von ``start.py`` haelt. Unter
    der eigenen, ausschliesslichen Sperre bekommt sie zuerst einen Namen,
    der keine Fassung ist: ein ``start.py``, das eben nach ihr greift, findet
    sie danach nicht mehr und waehlt neu. Gibt zurueck, ob sie weg ist.
    """
    try:
        sperre = os.open(ordner, os.O_RDONLY | os.O_DIRECTORY)
    except OSError:
        return False
    weg = ordner.with_name(f".weg-{ordner.name}")
    try:
        fcntl.flock(sperre, fcntl.LOCK_EX | fcntl.LOCK_NB)
        shutil.rmtree(weg, ignore_errors=True)      # was ein Abbruch liegen liess
        os.rename(ordner, weg)
    except OSError:                 # auch BlockingIOError: sie laeuft
        return False
    finally:
        os.close(sperre)
    shutil.rmtree(weg, ignore_errors=True)
    return True


def _nummer(name: str) -> Optional[tuple]:
    """Die Zahlen einer Fassung, wenn ``name`` eine ist -- sonst ``None``."""
    try:
        return fassung.zahlen(name)
    except ValueError:
        return None
