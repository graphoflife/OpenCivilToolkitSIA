"""
opencivil/programm/sperre.py -- was nur einer zugleich tun darf.

VERANTWORTUNG:
Das Programm laufen lassen (:mod:`~opencivil.programm.starter`), eine
Fassung holen (:mod:`~opencivil.programm.aktualisieren`), eine weglegen
(:func:`~opencivil.programm.paketordner.weglegen`): wer es tut, haelt eine
Sperre auf eine Datei (:func:`sperren`). Das System loest sie, wenn die
Datei zu ist oder der Prozess endet -- auch nach einem Absturz bleibt keine
stehen.

JE SYSTEM:
Unter Linux und macOS mit ``flock``. Windows sperrt nicht Dateien, sondern
Bytes darin, und jede Sperre gilt fuer einen allein: wer sperrt, haelt
alle Bytes von 0 bis :data:`SPANNE`. Eine geteilte Sperre -- die von
``start.py``, solange eine Fassung laeuft -- ist dort ein einziges Byte in
dieser Spanne, fuer jeden Prozess ein anderes: wer alle will, bekommt sie
nicht, solange einer eines haelt. Welches System, fragt hier Python selbst
und nicht :mod:`~opencivil.programm.system`: eine Sperre laesst sich nicht
vortaeuschen.
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import Optional

if os.name == "nt":
    import msvcrt
else:
    import fcntl

#: Unter Windows: die Bytes, die eine Sperre haelt. Eine geteilte haelt
#: eines davon (``start.py``); mehr laesst ``msvcrt.locking`` nicht zu.
SPANNE = 1 << 30


class Sperre:
    """Eine gehaltene Sperre, bis :meth:`freigeben` -- oder bis ``with`` endet."""

    def __init__(self, datei: int) -> None:
        self._datei: Optional[int] = datei

    def __enter__(self) -> "Sperre":
        return self

    def __exit__(self, *_: object) -> None:
        self.freigeben()

    def freigeben(self) -> None:
        if self._datei is None:
            return
        if os.name == "nt":
            # Ausdruecklich: beim Schliessen loest Windows sie nur irgendwann.
            try:
                os.lseek(self._datei, 0, os.SEEK_SET)
                msvcrt.locking(self._datei, msvcrt.LK_UNLCK, SPANNE)
            except OSError:
                pass
        os.close(self._datei)
        self._datei = None


def sperren(pfad: Path) -> Optional[Sperre]:
    """
    Sperrt die Datei ``pfad`` -- ``None``, wenn ein anderer sie oder einen
    Teil von ihr haelt. Die Sperre gilt, bis sie freigegeben ist oder der
    Prozess endet.
    """
    pfad.parent.mkdir(parents=True, exist_ok=True)
    datei = os.open(pfad, os.O_RDWR | os.O_CREAT, 0o644)
    try:
        if os.name == "nt":
            os.lseek(datei, 0, os.SEEK_SET)
            msvcrt.locking(datei, msvcrt.LK_NBLCK, SPANNE)
        else:
            fcntl.flock(datei, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError as fehler:
        os.close(datei)
        # Ein anderer haelt sie -- unter Windows sagt das jeder Fehler beim Sperren.
        if os.name == "nt" or isinstance(fehler, BlockingIOError):
            return None
        raise
    return Sperre(datei)
