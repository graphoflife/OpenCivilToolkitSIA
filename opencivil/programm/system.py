"""
opencivil/programm/system.py -- auf welchem System das Programm laeuft.

VERANTWORTUNG:
Eine Stelle, die es sagt (:func:`welches`): Linux, Windows oder macOS. Was
je System anders ist, fragt hier: die Ordner
(:mod:`~opencivil.programm.pfade`), das Fenster
(:mod:`~opencivil.programm.fenster`), das Menue
(:mod:`~opencivil.programm.menue`) und der Zugang fuer Claude
(:mod:`~opencivil.programm.einrichtung`). Ein Test stellt ein anderes
System ein, indem er :func:`welches` ersetzt.

Nur was das System selbst tun muss -- eine Datei sperren
(:mod:`~opencivil.programm.sperre`), eine Verknuepfung schreiben
(:mod:`~opencivil.programm.windows`) --, fragt das System, auf dem Python
wirklich laeuft, und nicht hier: das laesst sich nicht vortaeuschen. Es
pruefen die Rechner von GitHub, bei jeder Freigabe auf jedem System
(``.github/workflows/freigabe.yml``).

Was weder Windows noch macOS ist, etwa ein BSD, gilt als Linux: dieselben
Ordner nach XDG, dasselbe Menue.
"""

from __future__ import annotations

import sys

LINUX = "linux"
WINDOWS = "windows"
MAC = "mac"


def welches() -> str:
    """Das System, auf dem das Programm laeuft: :data:`LINUX`, :data:`WINDOWS` oder :data:`MAC`."""
    if sys.platform == "win32":
        return WINDOWS
    if sys.platform == "darwin":
        return MAC
    return LINUX
