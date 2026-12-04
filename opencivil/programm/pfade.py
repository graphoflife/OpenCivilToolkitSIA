"""
opencivil/programm/pfade.py -- wo das Programm seine Dateien hat.

VERANTWORTUNG:
Die Ordner des Programms im Benutzerordner, nach den Regeln des Systems
(:mod:`~opencivil.programm.system`):

- Linux, nach der XDG Base Directory Specification: der Zustand in
  ``~/.local/state/OpenCivil``, die Einstellungen in ``~/.config/OpenCivil``
  -- oder wo ``$XDG_STATE_HOME`` und ``$XDG_CONFIG_HOME`` hinzeigen.
- Windows: der Zustand in ``%LOCALAPPDATA%\\OpenCivil``, nur auf diesem
  Rechner, die Einstellungen in ``%APPDATA%\\OpenCivil``: sie wandern mit
  dem Benutzer von Rechner zu Rechner.
- macOS: beides in ``~/Library/Application Support/OpenCivil``; die Dateien
  heissen verschieden.

Die Arbeit des Benutzers liegt unter seinen Dokumenten, im Ordner
«OpenCivil» (:func:`dokumente`).
"""

from __future__ import annotations

import os
import re
from pathlib import Path

from opencivil.programm import system, windows

#: Der Name des Ordners, den das Programm an jedem seiner Orte anlegt.
NAME = "OpenCivil"

#: Was der Benutzer eingestellt hat, im Ordner :func:`einstellungen`: ob das
#: Programm beim ersten Start gefragt hat, wie Updates kommen.
EINSTELLUNGEN = "einstellungen.json"


def zustand() -> Path:
    """Was das Programm ueber sich selbst festhaelt: ob und wo es laeuft, sein Protokoll."""
    welches = system.welches()
    if welches == system.WINDOWS:
        return aus_umgebung("LOCALAPPDATA", "AppData/Local") / NAME
    if welches == system.MAC:
        return _mac()
    return aus_umgebung("XDG_STATE_HOME", ".local/state") / NAME


def einstellungen() -> Path:
    """Was sich das Programm fuer den Benutzer merkt, etwa ob es beim ersten Start schon gefragt hat."""
    welches = system.welches()
    if welches == system.WINDOWS:
        return aus_umgebung("APPDATA", "AppData/Roaming") / NAME
    if welches == system.MAC:
        return _mac()
    return aus_umgebung("XDG_CONFIG_HOME", ".config") / NAME


def dokumente() -> Path:
    """
    Was dem Benutzer gehoert, etwa der Arbeitsstand: der Ordner «OpenCivil»
    unter seinen Dokumenten. Welcher Ordner das ist, sagt unter Linux
    ``XDG_DOCUMENTS_DIR`` in ``user-dirs.dirs`` -- auf einem deutschen
    Linux meist «Dokumente» --, unter Windows das System selbst; sonst,
    und auf dem Mac, ``~/Documents``.
    """
    welches = system.welches()
    if welches == system.WINDOWS:
        return (windows.dokumente() or Path.home() / "Documents") / NAME
    if welches == system.MAC:
        return Path.home() / "Documents" / NAME
    return _benutzerordner("XDG_DOCUMENTS_DIR", "Documents") / NAME


def _mac() -> Path:
    """Wo ein Programm auf dem Mac ablegt, was es fuer sich braucht."""
    return Path.home() / "Library" / "Application Support" / NAME


def _benutzerordner(variable: str, vorgabe: str) -> Path:
    """
    Ein Ordner aus ``user-dirs.dirs`` -- dort steht er als ``"$HOME/…"`` oder
    als absoluter Pfad. Nur ``"$HOME"`` heisst: abgeschaltet, er ist der
    Benutzerordner selbst (so liest es auch GLib). Fehlt er, ``~/vorgabe``.
    """
    try:
        text = (aus_umgebung("XDG_CONFIG_HOME", ".config") / "user-dirs.dirs").read_text(
            encoding="utf-8")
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


def aus_umgebung(variable: str, vorgabe: str) -> Path:
    """
    Der Ordner, den die Umgebungsvariable ``variable`` nennt -- fehlt sie
    oder ist ihr Pfad nicht absolut, ``~/vorgabe``, wie die Spezifikation
    von XDG es will und wie es unter Windows ``%APPDATA%`` meint.
    """
    wert = os.environ.get(variable, "")
    return Path(wert) if os.path.isabs(wert) else Path.home() / vorgabe
