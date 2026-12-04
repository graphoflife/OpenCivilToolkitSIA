"""
opencivil/programm/pfade.py -- wo das Programm seine Dateien hat.

VERANTWORTUNG:
Die Ordner des Programms im Benutzerordner, nach den Regeln des Systems --
unter Linux nach der XDG Base Directory Specification. Windows und macOS
folgen mit ihren Paketen.
"""

from __future__ import annotations

import os
from pathlib import Path

#: Der Name des Ordners, den das Programm an jedem seiner Orte anlegt.
NAME = "OpenCivil"


def zustand() -> Path:
    """
    Was das Programm ueber sich selbst festhaelt -- ob und wo es laeuft:
    ``$XDG_STATE_HOME/OpenCivil``, sonst ``~/.local/state/OpenCivil``.
    """
    return xdg("XDG_STATE_HOME", ".local/state") / NAME


def xdg(variable: str, vorgabe: str) -> Path:
    """
    Der Ordner, den die Umgebungsvariable ``variable`` nennt -- fehlt sie
    oder ist ihr Pfad nicht absolut, ``~/vorgabe``, wie die Spezifikation
    es will.
    """
    wert = os.environ.get(variable, "")
    return Path(wert) if os.path.isabs(wert) else Path.home() / vorgabe
