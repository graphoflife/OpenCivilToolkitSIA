"""
opencivil/programm/system.py -- was das Programm je System anders macht.

VERANTWORTUNG:
Je System ein Objekt -- :data:`LINUX`, :data:`WINDOWS` und :data:`MAC` -- mit
allem, worin sich die Systeme fuer das Programm unterscheiden:

- die Ordner im Benutzerordner: wo Programme ihren Zustand und ihre
  Einstellungen ablegen (:attr:`System.zustand`, :attr:`System.einstellungen`),
  wo die Dokumente liegen (:meth:`System.dokumente`), wo das Menue seine
  Eintraege sucht (:meth:`System.programme`) und Claude Desktop seine
  Einstellungen hat (:meth:`System.claude_datei`);
- was im Paket liegt: das Python, die Starter und das Zeichen fuer das Menue;
- wie Claude den Zugang fuer MCP startet (:meth:`System.zugang`) und wie eine
  Befehlszeile im Terminal des Systems aussieht (:meth:`System.befehlszeile`);
- welche Browser ein eigenes Fenster oeffnen (:meth:`System.browser`,
  :meth:`System.fenster`).

Welches gilt, sagt :func:`welches`. Wer etwas je System braucht, fragt das
Objekt und nicht nach seinem Namen. Ein Test stellt ein anderes System ein,
indem er :func:`welches` ersetzt. Bis 2026-12-11 war das System ein Wort:
sechs Module fragten an 27 Stellen mit ``if`` danach, und vier Tabellen
hielten je System einen Wert.

Nur was das System selbst tun muss -- eine Datei sperren
(:mod:`~opencivil.programm.sperre`), eine Verknuepfung schreiben
(:mod:`~opencivil.programm.windows`) --, fragt das System, auf dem Python
wirklich laeuft, und nicht hier: das laesst sich nicht vortaeuschen. Es
pruefen die Rechner von GitHub, bei jeder Freigabe auf jedem System
(``.github/workflows/freigabe.yml``); dort fragt auch die Probe des Pakets
nach dem System, wo sie tut, was nur es kann (``werkzeug/paketprobe.py``).

Was weder Windows noch macOS ist, etwa ein BSD, gilt als Linux: dieselben
Ordner nach XDG, dasselbe Menue.
"""

from __future__ import annotations

import os
import re
import shlex
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path, PurePath, PurePosixPath
from typing import Any, Dict, List, Optional, Tuple

from opencivil.programm import paketordner, windows

#: Die Einstellungen von Claude Desktop, in ihrem Ordner.
CLAUDE_DATEI = "claude_desktop_config.json"


@dataclass(frozen=True)
class Ort:
    """
    Ein Ordner im Benutzerordner: wohin die Umgebungsvariable ``variable``
    zeigt -- fehlt sie oder ist ihr Pfad nicht absolut, ``~/unter``, wie die
    Spezifikation von XDG es will und wie es unter Windows ``%APPDATA%``
    meint. Ohne Variable immer ``~/unter``.
    """

    variable: Optional[str]
    unter: str

    def pfad(self) -> Path:
        wert = os.environ.get(self.variable, "") if self.variable else ""
        return Path(wert) if os.path.isabs(wert) else Path.home() / self.unter


@dataclass(frozen=True)
class System:
    """
    Ein System, wie das Programm es kennt (Dateikopf). Die Pfade im Paket
    stehen vom Paketordner aus, mit «/». Was eine Methode hier tut, gilt,
    wo ein System es nicht anders macht.
    """

    #: Wie es heisst: «linux», «windows» oder «mac».
    name: str
    #: Wo Programme festhalten, was nur diesen Rechner angeht -- das Programm
    #: etwa, ob und wo es laeuft --, und wo sie sich merken, was der Benutzer
    #: eingestellt hat.
    zustand: Ort
    einstellungen: Ort
    #: Im Paket: das Python, und das, das ohne Konsole startet -- wo es keine
    #: Konsole gibt, dasselbe.
    python: str
    python_ohne_konsole: str
    #: Im Paket: das Zeichen fuer das Menue, in dem Format, das das Menue liest.
    zeichen: str
    #: Im Paket: der Starter fuer den Doppelklick, der fuer MCP, und andere,
    #: die einer von ihnen ruft.
    doppelklick: str
    mcp: str
    weitere_starter: Tuple[str, ...] = ()
    #: Wie eine Textdatei im Paket endet, und ob ein Starter das Recht zum
    #: Ausfuehren braucht: Windows liest Stapeldateien mit CRLF und fragt
    #: nicht nach dem Recht.
    zeilenende: str = "\n"
    ausfuehrbar: bool = True

    @property
    def starter(self) -> Tuple[str, ...]:
        """Alle Starter im Paket, sortiert."""
        return tuple(sorted({self.doppelklick, self.mcp, *self.weitere_starter}))

    def orte(self) -> Tuple[Ort, ...]:
        """
        Jeder Ort, den das Programm auf dem System fragt -- eine Pruefung in
        einem leeren Benutzerordner setzt ihre Variablen
        (``werkzeug/paketprobe.py``).
        """
        return (self.zustand, self.einstellungen)

    def dokumente(self) -> Path:
        """Der Ordner der Dokumente des Benutzers."""
        return Path.home() / "Documents"

    def programme(self) -> Path:
        """Der Ordner, in dem das Menue der Programme seine Eintraege sucht."""
        raise NotImplementedError

    def claude_datei(self) -> Path:
        """Die Einstellungen von Claude Desktop: wo jedes Programm sie ablegt."""
        return self.einstellungen.pfad() / "Claude" / CLAUDE_DATEI

    def zugang(self, paket: PurePath) -> Dict[str, Any]:
        """Wie Claude den Zugang fuer MCP des Pakets in ``paket`` startet: mit seinem Starter."""
        return {"command": str(paket / self.mcp)}

    @property
    def zugang_startet(self) -> str:
        """Was der Zugang startet, vom Paketordner aus -- daran erkennt das Programm sein Paket."""
        return self.mcp

    def befehlszeile(self, befehl: List[str]) -> str:
        """``befehl`` als Zeile fuer ein Terminal des Systems."""
        return shlex.join(befehl)

    def browser(self) -> List[str]:
        """Die Browser, die ein eigenes Fenster koennen, in der Reihenfolge der Suche."""
        raise NotImplementedError

    def fenster(self, browser: str, adresse: str) -> List[str]:
        """Der Befehl, der ``adresse`` mit dem ``browser`` in einem eigenen Fenster oeffnet."""
        return [browser, f"--app={adresse}"]


#: Unter Linux: die Befehle der Browser aus der Familie von Chromium, die ein
#: eigenes Fenster koennen, in der Reihenfolge, in der sie gesucht werden.
CHROMIUM = ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser",
            "microsoft-edge", "microsoft-edge-stable", "brave-browser", "brave")

#: Auf dem Mac: dieselben als Programme, in derselben Reihenfolge.
MAC_PROGRAMME = ("Google Chrome.app", "Chromium.app", "Microsoft Edge.app", "Brave Browser.app")

#: Unter Linux: wo Programme ablegen, was dem Benutzer gehoert -- darin sucht
#: das Menue seine Eintraege.
XDG_DATEN = Ort("XDG_DATA_HOME", ".local/share")


@dataclass(frozen=True)
class _Linux(System):
    """
    Die Ordner nach der XDG Base Directory Specification, die Dokumente nach
    ``user-dirs.dirs``, das Menue nach der Desktop Entry Specification. Die
    Browser findet es ueber ihren Befehl.
    """

    def dokumente(self) -> Path:
        """
        Welcher Ordner das ist, sagt ``XDG_DOCUMENTS_DIR`` in ``user-dirs.dirs``
        bei den Einstellungen -- auf einem deutschen Linux meist «Dokumente».
        Dort steht er als ``"$HOME/…"`` oder als absoluter Pfad. Nur
        ``"$HOME"`` heisst: abgeschaltet, er ist der Benutzerordner selbst (so
        liest es auch GLib). Fehlt er, ``~/Documents``.
        """
        try:
            text = (self.einstellungen.pfad() / "user-dirs.dirs").read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            text = ""
        treffer = re.search(r'^XDG_DOCUMENTS_DIR="([^"]*)"\s*$', text, re.MULTILINE)
        if treffer:
            wert = treffer.group(1)
            if wert == "$HOME" or wert.startswith("$HOME/"):
                return Path.home() / wert[len("$HOME/"):]
            if os.path.isabs(wert):
                return Path(wert)
        return super().dokumente()

    def programme(self) -> Path:
        return XDG_DATEN.pfad() / "applications"

    def orte(self) -> Tuple[Ort, ...]:
        return (*super().orte(), XDG_DATEN)

    def browser(self) -> List[str]:
        return list(CHROMIUM)


@dataclass(frozen=True)
class _Windows(System):
    """
    Der Zustand bleibt auf diesem Rechner (``%LOCALAPPDATA%``), die
    Einstellungen wandern mit dem Benutzer von Rechner zu Rechner
    (``%APPDATA%``). Menue und Claude starten das Python des Pakets selbst
    (:func:`~opencivil.programm.paketordner.aufruf`): einen Starter ``.cmd``
    startete nicht jedes Programm ohne eine Konsole dazwischen. Die Browser
    liegen an ihren gewohnten Orten; Edge ist immer da.
    """

    def dokumente(self) -> Path:
        """Die Dokumente, wie das System sie nennt -- auch wo OneDrive sie haelt."""
        return windows.dokumente() or super().dokumente()

    def programme(self) -> Path:
        return self.einstellungen.pfad() / "Microsoft" / "Windows" / "Start Menu" / "Programs"

    def claude_datei(self) -> Path:
        """
        Claude aus dem Microsoft Store hat einen eigenen Ordner unter
        ``%LOCALAPPDATA%\\Packages``, wo auch der Zustand liegt -- nach
        Vorgabe, nicht nachgeschlagen: gibt es ihn, gilt er.
        """
        pakete = self.zustand.pfad() / "Packages"
        for ordner in sorted(pakete.glob("Claude_*")) if pakete.is_dir() else ():
            if (ordner / "LocalCache" / "Roaming" / "Claude").is_dir():
                return ordner / "LocalCache" / "Roaming" / "Claude" / CLAUDE_DATEI
        return super().claude_datei()

    def zugang(self, paket: PurePath) -> Dict[str, Any]:
        befehl, *argumente = paketordner.aufruf(paket, "opencivil.mcp", self.python)
        return {"command": befehl, "args": argumente}

    @property
    def zugang_startet(self) -> str:
        return self.python

    def befehlszeile(self, befehl: List[str]) -> str:
        return subprocess.list2cmdline(befehl)

    def browser(self) -> List[str]:
        """Chrome, Chromium, Edge und Brave -- fuer alle oder nur fuer diesen Benutzer."""
        alle = [os.environ.get(v) for v in ("ProgramFiles", "ProgramFiles(x86)", "LOCALAPPDATA")]
        orte = [Path(ort) for ort in alle if ort]
        unter = ("Google/Chrome/Application/chrome.exe", "Chromium/Application/chrome.exe",
                 "Microsoft/Edge/Application/msedge.exe",
                 "BraveSoftware/Brave-Browser/Application/brave.exe")
        return [str(ort.joinpath(*u.split("/"))) for u in unter for ort in orte]


@dataclass(frozen=True)
class _Mac(System):
    """
    Zustand und Einstellungen beide unter ``~/Library/Application Support``;
    die Dateien darin heissen verschieden. Ins Menue kommt ein kleines
    Programm unter ``~/Applications``. Die Browser sind Programme, die
    ``open`` startet: einer, der schon laeuft, oeffnet dann nur das Fenster.
    """

    def programme(self) -> Path:
        return Path.home() / "Applications"

    def browser(self) -> List[str]:
        """
        Fuer alle und fuer diesen Benutzer -- Pfade des Mac, mit «/», auch wo
        ein Test die Regel auf einem anderen System prueft.
        """
        heim = PurePosixPath(Path.home().as_posix())
        return [str(ordner / name) for name in MAC_PROGRAMME
                for ordner in (PurePosixPath("/Applications"), heim / "Applications")]

    def fenster(self, browser: str, adresse: str) -> List[str]:
        return ["open", "-n", "-a", browser, "--args", f"--app={adresse}"]


LINUX: System = _Linux(
    name="linux",
    zustand=Ort("XDG_STATE_HOME", ".local/state"),
    einstellungen=Ort("XDG_CONFIG_HOME", ".config"),
    python="python/bin/python3", python_ohne_konsole="python/bin/python3",
    zeichen="OpenCivil.svg",
    doppelklick=paketordner.STARTER, mcp=paketordner.MCP_STARTER,
)

WINDOWS: System = _Windows(
    name="windows",
    zustand=Ort("LOCALAPPDATA", "AppData/Local"),
    einstellungen=Ort("APPDATA", "AppData/Roaming"),
    python="python/python.exe", python_ohne_konsole="python/pythonw.exe",
    zeichen="OpenCivil.ico",
    doppelklick="OpenCivil.cmd", mcp="opencivil-mcp.cmd",
    zeilenende="\r\n", ausfuehrbar=False,
)

#: Auf dem Mac ruft der Starter fuer den Doppelklick den fuers Terminal,
#: ``OpenCivil``, wie das Programm im Ordner Programme.
MAC: System = _Mac(
    name="mac",
    zustand=Ort(None, "Library/Application Support"),
    einstellungen=Ort(None, "Library/Application Support"),
    python="python/bin/python3", python_ohne_konsole="python/bin/python3",
    zeichen="OpenCivil.icns",
    doppelklick="OpenCivil.command", mcp=paketordner.MCP_STARTER,
    weitere_starter=(paketordner.STARTER,),
)


def welches() -> System:
    """Das System, auf dem das Programm laeuft: :data:`LINUX`, :data:`WINDOWS` oder :data:`MAC`."""
    if sys.platform == "win32":
        return WINDOWS
    if sys.platform == "darwin":
        return MAC
    return LINUX
