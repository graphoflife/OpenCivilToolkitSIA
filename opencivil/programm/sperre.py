"""
opencivil/programm/sperre.py -- was nur einer zugleich tun darf.

VERANTWORTUNG:
Das Programm laufen lassen (:mod:`~opencivil.programm.starter`), eine
Fassung holen (:mod:`~opencivil.programm.aktualisieren`): wer es tut, haelt
eine Sperre auf eine Datei (:func:`sperren`). Das System loest sie, wenn die
Datei zu ist oder der Prozess endet -- auch nach einem Absturz bleibt keine
stehen.
"""

from __future__ import annotations

import fcntl
from pathlib import Path
from typing import BinaryIO, Optional


def sperren(pfad: Path) -> Optional[BinaryIO]:
    """
    Die Datei ``pfad``, offen und gesperrt -- ``None``, wenn ein anderer
    Prozess sie haelt. Die Sperre gilt, bis die Datei zu ist oder der Prozess
    endet.
    """
    pfad.parent.mkdir(parents=True, exist_ok=True)
    datei = open(pfad, "ab")
    try:
        fcntl.flock(datei, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        datei.close()
        return None
    return datei
