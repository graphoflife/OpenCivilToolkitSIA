"""
opencivil/programm/fenster.py -- das Fenster des Programms.

VERANTWORTUNG:
Oeffnet die Oberflaeche in einem eigenen Fenster, ohne Adressleiste und
Reiter: mit einem Browser aus der Familie von Chromium -- Chrome, Chromium,
Edge oder Brave -- ueber ``--app``. Ist keiner da, in einem Reiter des
Standardbrowsers. Sonst spielt der Browser keine Rolle: ob das Fenster noch
offen ist, sagt die Seite selbst (:mod:`opencivil.programm.anwesenheit`).

JE SYSTEM (:mod:`~opencivil.programm.system`):
Unter Linux findet es die Browser ueber ihren Befehl (:data:`CHROMIUM`),
unter Windows an ihren gewohnten Orten (:func:`_windows`) -- Edge ist dort
immer da --, auf dem Mac als Programm unter ``/Applications``
(:data:`MAC`), das ``open`` startet: ein Browser, der schon laeuft, oeffnet
dann nur das Fenster.

KEIN EIGENES PROFIL:
Das Fenster gehoert zum gewohnten Profil des Browsers. An dessen
Einstellungen aendert das Programm nichts, und ein Chromium als Snap duerfte
ein eigenes Profil in einem versteckten Ordner gar nicht anlegen.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import threading
import webbrowser
from pathlib import Path, PurePosixPath
from typing import Callable, List, Optional

from opencivil.programm import system

#: Unter Linux: die Befehle der Browser, die ein eigenes Fenster koennen, in
#: der Reihenfolge, in der sie gesucht werden.
CHROMIUM = ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser",
            "microsoft-edge", "microsoft-edge-stable", "brave-browser", "brave")

#: Auf dem Mac: dieselben als Programme, in derselben Reihenfolge.
MAC = ("Google Chrome.app", "Chromium.app", "Microsoft Edge.app", "Brave Browser.app")


def befehl(adresse: str,
           finden: Callable[[str], Optional[str]] = None) -> Optional[List[str]]:
    """
    Der Befehl fuer ein eigenes Fenster an ``adresse`` -- ``None``, wo kein
    Browser es kann. ``finden`` sagt, ob es einen Browser gibt: es bekommt
    einen Befehl oder einen absoluten Pfad und gibt zurueck, was startet.
    """
    finden = finden or _finden
    welches = system.welches()
    if welches == system.MAC:
        for programm in _mac():
            if finden(programm):
                return ["open", "-n", "-a", programm, "--args", f"--app={adresse}"]
        return None
    for name in _windows() if welches == system.WINDOWS else CHROMIUM:
        pfad = finden(name)
        if pfad:
            return [pfad, f"--app={adresse}"]
    return None


def oeffnen(adresse: str) -> None:
    """Oeffnet ``adresse`` in einem eigenen Fenster, sonst im Standardbrowser."""
    argumente = befehl(adresse)
    if argumente is not None:
        try:
            # Eine eigene Sitzung: endet das Programm, bleibt der Browser.
            browser = subprocess.Popen(argumente, stdin=subprocess.DEVNULL,
                                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                                       start_new_session=True)
        except OSError:
            pass
        else:
            # Holt ihn ab, wenn er endet -- er bliebe sonst als Zombie stehen.
            threading.Thread(target=browser.wait, daemon=True).start()
            return
    webbrowser.open(adresse)


def _finden(name: str) -> Optional[str]:
    """Ein Befehl ueber den Suchpfad, ein absoluter Pfad, wo es ihn gibt."""
    if os.path.isabs(name):
        return name if os.path.exists(name) else None
    return shutil.which(name)


def _windows() -> List[str]:
    """Wo unter Windows Chrome, Chromium, Edge und Brave liegen -- fuer alle oder nur fuer diesen Benutzer."""
    alle = [os.environ.get(v) for v in ("ProgramFiles", "ProgramFiles(x86)", "LOCALAPPDATA")]
    orte = [Path(ort) for ort in alle if ort]
    unter = ("Google/Chrome/Application/chrome.exe", "Chromium/Application/chrome.exe",
             "Microsoft/Edge/Application/msedge.exe",
             "BraveSoftware/Brave-Browser/Application/brave.exe")
    return [str(ort.joinpath(*u.split("/"))) for u in unter for ort in orte]


def _mac() -> List[str]:
    """
    Die Browser als Programme, fuer alle und fuer diesen Benutzer -- Pfade
    des Mac, mit «/», auch wo ein Test die Regel auf einem anderen System prueft.
    """
    heim = PurePosixPath(Path.home().as_posix())
    return [str(ordner / name) for name in MAC
            for ordner in (PurePosixPath("/Applications"), heim / "Applications")]
