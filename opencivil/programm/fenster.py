"""
opencivil/programm/fenster.py -- das Fenster des Programms.

VERANTWORTUNG:
Oeffnet die Oberflaeche in einem eigenen Fenster, ohne Adressleiste und
Reiter: mit einem Browser aus der Familie von Chromium -- Chrome, Chromium,
Edge oder Brave -- ueber ``--app``. Ist keiner da, in einem Reiter des
Standardbrowsers. Sonst spielt der Browser keine Rolle: ob das Fenster noch
offen ist, sagt die Seite selbst (:mod:`opencivil.programm.anwesenheit`).

KEIN EIGENES PROFIL:
Das Fenster gehoert zum gewohnten Profil des Browsers. An dessen
Einstellungen aendert das Programm nichts, und ein Chromium als Snap duerfte
ein eigenes Profil in einem versteckten Ordner gar nicht anlegen.
"""

from __future__ import annotations

import shutil
import subprocess
import threading
import webbrowser
from typing import Callable, List, Optional

#: Die Browser, die ein eigenes Fenster koennen, in der Reihenfolge, in der sie gesucht werden.
CHROMIUM = ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser",
            "microsoft-edge", "microsoft-edge-stable", "brave-browser", "brave")


def befehl(adresse: str,
           suchen: Callable[[str], Optional[str]] = shutil.which) -> Optional[List[str]]:
    """Der Befehl fuer ein eigenes Fenster an ``adresse`` -- ``None``, wo kein Browser es kann."""
    for name in CHROMIUM:
        pfad = suchen(name)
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
