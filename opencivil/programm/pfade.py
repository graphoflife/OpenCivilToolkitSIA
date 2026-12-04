"""
opencivil/programm/pfade.py -- wo das Programm seine Dateien hat.

VERANTWORTUNG:
Die Ordner des Programms im Benutzerordner, nach den Regeln des Systems --
unter Linux nach der XDG Base Directory Specification. Windows und macOS
folgen mit ihren Paketen.
"""

from __future__ import annotations

import os
import re
from pathlib import Path

#: Der Name des Ordners, den das Programm an jedem seiner Orte anlegt.
NAME = "OpenCivil"

#: Was der Benutzer eingestellt hat, im Ordner :func:`einstellungen`: ob das
#: Programm beim ersten Start gefragt hat, wie Updates kommen.
EINSTELLUNGEN = "einstellungen.json"


def zustand() -> Path:
    """
    Was das Programm ueber sich selbst festhaelt -- ob und wo es laeuft:
    ``$XDG_STATE_HOME/OpenCivil``, sonst ``~/.local/state/OpenCivil``.
    """
    return xdg("XDG_STATE_HOME", ".local/state") / NAME


def einstellungen() -> Path:
    """
    Was sich das Programm fuer den Benutzer merkt, etwa ob es beim ersten
    Start schon gefragt hat: ``$XDG_CONFIG_HOME/OpenCivil``, sonst
    ``~/.config/OpenCivil``.
    """
    return xdg("XDG_CONFIG_HOME", ".config") / NAME


def dokumente() -> Path:
    """
    Was dem Benutzer gehoert, etwa der Arbeitsstand: der Ordner «OpenCivil»
    unter seinen Dokumenten. Welcher Ordner das ist, sagt
    ``XDG_DOCUMENTS_DIR`` in ``user-dirs.dirs`` -- auf einem deutschen
    Linux meist «Dokumente» --, sonst ``~/Documents``.
    """
    return _benutzerordner("XDG_DOCUMENTS_DIR", "Documents") / NAME


def _benutzerordner(variable: str, vorgabe: str) -> Path:
    """
    Ein Ordner aus ``user-dirs.dirs`` -- dort steht er als ``"$HOME/…"`` oder
    als absoluter Pfad. Nur ``"$HOME"`` heisst: abgeschaltet, er ist der
    Benutzerordner selbst (so liest es auch GLib). Fehlt er, ``~/vorgabe``.
    """
    try:
        text = (xdg("XDG_CONFIG_HOME", ".config") / "user-dirs.dirs").read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        text = ""
    treffer = re.search(rf'^{variable}="([^"]*)"\s*$', text, re.MULTILINE)
    if treffer:
        wert = treffer.group(1)
        if wert == "$HOME" or wert.startswith("$HOME/"):
            return Path.home() / wert[len("$HOME/"):]
        if os.path.isabs(wert):
            return Path(wert)
    return Path.home() / vorgabe


def xdg(variable: str, vorgabe: str) -> Path:
    """
    Der Ordner, den die Umgebungsvariable ``variable`` nennt -- fehlt sie
    oder ist ihr Pfad nicht absolut, ``~/vorgabe``, wie die Spezifikation
    es will.
    """
    wert = os.environ.get(variable, "")
    return Path(wert) if os.path.isabs(wert) else Path.home() / vorgabe
