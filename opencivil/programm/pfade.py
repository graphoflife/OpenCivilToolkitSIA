"""
opencivil/programm/pfade.py -- wo das Programm seine Dateien hat.

VERANTWORTUNG:
Die Ordner des Programms im Benutzerordner: je einer «OpenCivil» an den
Orten, die das System (:mod:`~opencivil.programm.system`) dafuer hat --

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

from pathlib import Path

from opencivil.programm import system

#: Der Name des Ordners, den das Programm an jedem seiner Orte anlegt.
NAME = "OpenCivil"

#: Was der Benutzer eingestellt hat, im Ordner :func:`einstellungen`: ob das
#: Programm beim ersten Start gefragt hat, wie Updates kommen.
EINSTELLUNGEN = "einstellungen.json"


def zustand() -> Path:
    """Was das Programm ueber sich selbst festhaelt: ob und wo es laeuft, sein Protokoll."""
    return system.welches().zustand.pfad() / NAME


def einstellungen() -> Path:
    """Was sich das Programm fuer den Benutzer merkt, etwa ob es beim ersten Start schon gefragt hat."""
    return system.welches().einstellungen.pfad() / NAME


def dokumente() -> Path:
    """Was dem Benutzer gehoert, etwa der Arbeitsstand: «OpenCivil» unter seinen Dokumenten."""
    return system.welches().dokumente() / NAME
