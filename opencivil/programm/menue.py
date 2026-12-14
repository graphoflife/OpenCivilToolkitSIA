"""
opencivil/programm/menue.py -- der Eintrag des Programms im Menue, je System.

VERANTWORTUNG:
Wie das Programm dort steht, wo man Programme startet (:func:`fuer`):

- Linux: eine Datei nach der Desktop Entry Specification unter
  ``$XDG_DATA_HOME/applications`` (:class:`LinuxMenue`);
- Windows: eine Verknuepfung im Startmenue des Benutzers, auf das Python
  des Pakets ohne Konsole (:class:`WindowsMenue`);
- macOS: ein kleines Programm unter ``~/Applications``, das Launchpad und
  Spotlight finden (:class:`MacMenue`).

Jede Art gehoert zu einem System (:attr:`Menue.system`): sein Ordner fuer
das Menue, sein Python, sein Zeichen. Sie sagt, auf welches Paket ihr
Eintrag zeigt (:meth:`Menue.ziel`), schreibt ihn fuer ein Paket
(:meth:`Menue.schreiben`) und loescht ihn (:meth:`Menue.loeschen`). Was
eingerichtet ist, steht im Eintrag selbst -- gemerkt wird nichts. Wann
eingetragen wird, entscheidet :mod:`~opencivil.programm.einrichtung`.

AUS DEM MENUE:
startet das Programm ohne Terminal; was es meldet, kommt darum in sein
Protokoll (``--protokoll``).
"""

from __future__ import annotations

import plistlib
import re
import shlex
import shutil
from pathlib import Path
from typing import Optional, Tuple, Type

from opencivil.core.sprache import T
from opencivil.programm import NAME, paketordner, windows
from opencivil.programm.paketordner import START, STARTER
from opencivil.programm.system import LINUX, MAC, WINDOWS, System
from opencivil.projekt.datei import DateiFehler, schreiben

#: Die Datei des Eintrags unter Linux, unter ``$XDG_DATA_HOME/applications``:
#: mit der Adresse des Repos davor, wie die Desktop Entry Specification es
#: empfiehlt -- so heisst keine andere. Auf dem Mac heisst das Programm so.
KENNUNG = "io.github.graphoflife.OpenCivilToolkitSIA"
MENUEDATEI = f"{KENNUNG}.desktop"

#: Was der Eintrag ueber das Programm sagt.
GATTUNG = "Tragwerksnachweise nach SIA"
BESCHREIBUNG = "Bemessung nach SIA 262 und SIA 267, jede Rechnung mit ihrer Herleitung"


class Menue:
    """Der Eintrag in ``datei``. :attr:`titel` und :attr:`wo` sagen es dem Benutzer."""

    #: Fuer welches System die Art ist, und wie ihr Eintrag im Ordner heisst,
    #: in dem das Menue des Systems sucht (:meth:`System.programme`).
    system: System
    dateiname: str

    #: Wie der Schalter heisst, und wo der Eintrag steht, mitten im Satz.
    titel = T("Im Menü der Programme")
    wo = T("im Menü der Programme")

    def __init__(self, datei: Path) -> None:
        self.datei = datei

    def ziel(self) -> Optional[Path]:
        """Das Paket, auf das der Eintrag zeigt -- ``None``, wo keiner ist oder er nicht dorthin zeigt."""
        raise NotImplementedError

    def schreiben(self, paket: Path) -> None:
        """Schreibt den Eintrag fuer das Paket in ``paket``; was nicht geht, sagt ein :class:`DateiFehler`."""
        raise NotImplementedError

    def loeschen(self) -> None:
        try:
            self.datei.unlink(missing_ok=True)
        except OSError as fehler:
            raise DateiFehler(T("{datei} lässt sich nicht löschen: {grund}.",
                                datei=self.datei, grund=fehler.strerror)) from None


def fuer(welches: System) -> Menue:
    """Der Eintrag fuer das System ``welches``, an seinem Ort im Benutzerordner."""
    art = next(art for art in ARTEN if art.system == welches)
    return art(welches.programme() / art.dateiname)


def paket_aus(pfad: Path, relativ: str) -> Optional[Path]:
    """
    Das Paket, in dem ``pfad`` unter ``relativ`` liegt -- etwa der Starter
    ``OpenCivil`` --, ``None``, wo ``pfad`` nicht absolut ist oder anders
    heisst. Unter Windows zaehlt Gross und klein nicht, wie im System.
    """
    teile = relativ.split("/")
    if not pfad.is_absolute() or len(pfad.parts) <= len(teile):
        return None
    if type(pfad)(*pfad.parts[-len(teile):]) != type(pfad)(*teile):
        return None
    return pfad.parents[len(teile) - 1]


def verwaist(paket: Path) -> bool:
    """Ob es das Paket in ``paket`` dort nicht mehr gibt."""
    return not (paket / START).is_file()


# ===========================================================================
# Linux: eine .desktop-Datei
# ===========================================================================


class LinuxMenue(Menue):

    system = LINUX
    dateiname = MENUEDATEI

    def ziel(self) -> Optional[Path]:
        try:
            text = self.datei.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            return None
        treffer = re.search(r"^TryExec=(.*)$", text, re.MULTILINE)
        return paket_aus(Path(_desktop_lesen(treffer.group(1))), STARTER) if treffer else None

    def schreiben(self, paket: Path) -> None:
        schreiben(self.datei, desktop(paket))


def desktop(paket: Path) -> str:
    """
    Der Eintrag im Menue fuer das Paket in ``paket``, nach der Desktop Entry
    Specification 1.5. Mit ``TryExec`` blendet das Menue ihn aus, sobald
    der Starter nicht mehr dort liegt.
    """
    starter = paket / STARTER
    zeilen = {
        "Type": "Application",
        "Version": "1.5",
        "Name": NAME,
        "GenericName": GATTUNG,
        "Comment": BESCHREIBUNG,
        "Exec": f"{_desktop_befehl(starter)} --protokoll",
        "TryExec": _desktop_wert(str(starter)),
        "Icon": _desktop_wert(str(paket / LINUX.zeichen)),
        "Terminal": "false",
        "StartupNotify": "false",
        "Categories": "Science;Engineering;",
        "Keywords": "SIA;Statik;Bemessung;Stahlbeton;Geotechnik;",
    }
    return "[Desktop Entry]\n" + "".join(f"{k}={v}\n" for k, v in zeilen.items())


def _desktop_wert(text: str) -> str:
    """Ein Wert der Art «string»: Rueckstrich, Zeilenwechsel und Tabulator mit Escape."""
    return text.translate({ord("\\"): "\\\\", ord("\n"): "\\n", ord("\t"): "\\t", ord("\r"): "\\r"})


def _desktop_lesen(wert: str) -> str:
    """Ein Wert der Art «string», wie er war (:func:`_desktop_wert`)."""
    escapes = {"s": " ", "n": "\n", "t": "\t", "r": "\r"}
    return re.sub(r"\\(.)", lambda t: escapes.get(t.group(1), t.group(1)), wert)


def _desktop_befehl(pfad: Path) -> str:
    """
    Ein Programm fuer «Exec»: in Anfuehrungszeichen, darin «"», «`», «$» und
    der Rueckstrich mit einem Rueckstrich davor, darueber die Escapes von
    :func:`_desktop_wert`, und «%» doppelt. Ein Pfad mit Leerzeichen,
    Anfuehrungszeichen oder Prozent startet so, wie er ist.
    """
    gequotet = '"' + re.sub(r'(["`$\\])', r"\\\1", str(pfad)) + '"'
    return _desktop_wert(gequotet).replace("%", "%%")


# ===========================================================================
# Windows: eine Verknuepfung im Startmenue
# ===========================================================================


class WindowsMenue(Menue):
    """
    Die Verknuepfung startet das Python des Pakets ohne Konsole, wie die
    Starter es tun (:func:`~opencivil.programm.paketordner.aufruf`): ein
    Starter ``.cmd`` oeffnete eine.
    """

    system = WINDOWS
    dateiname = f"{NAME}.lnk"
    titel = T("Im Startmenü")
    wo = T("im Startmenü")

    def ziel(self) -> Optional[Path]:
        gelesen = windows.verknuepfung_lesen(self.datei)
        return paket_aus(Path(gelesen[0]), self.system.python_ohne_konsole) if gelesen else None

    def schreiben(self, paket: Path) -> None:
        python, *argumente = paketordner.aufruf(paket, "opencivil.programm",
                                                self.system.python_ohne_konsole)
        try:
            windows.verknuepfung_schreiben(
                self.datei, python, self.system.befehlszeile([*argumente, "--protokoll"]),
                str(paket), str(paket / self.system.zeichen), BESCHREIBUNG)
        except OSError as fehler:
            raise DateiFehler(T("{datei} lässt sich nicht schreiben: "
                                "{grund}.",
                                datei=self.datei, grund=fehler.strerror or str(fehler))) from None


# ===========================================================================
# macOS: ein Programm unter ~/Applications
# ===========================================================================


class MacMenue(Menue):
    """
    Ein Programm mit einem Skript statt einer Binaerdatei: es ruft den
    Starter des Pakets. Es entsteht hier, auf dem Rechner, und traegt darum
    keine Quarantaene -- macOS startet es ohne Rueckfrage. Ohne Symbol im
    Dock (``LSUIElement``): das Fenster ist das des Browsers.
    """

    system = MAC
    dateiname = f"{NAME}.app"
    titel = T("Im Ordner Programme")
    wo = T("im Ordner Programme")

    @property
    def skript(self) -> Path:
        return self.datei / "Contents" / "MacOS" / NAME

    def ziel(self) -> Optional[Path]:
        try:
            text = self.skript.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            return None
        for zeile in text.splitlines():
            if zeile.startswith("exec "):
                try:
                    teile = shlex.split(zeile)
                except ValueError:
                    return None
                return paket_aus(Path(teile[1]), STARTER) if len(teile) > 1 else None
        return None

    def schreiben(self, paket: Path) -> None:
        neu = self.datei.with_name(f".{self.datei.name}.entsteht")
        alt = self.datei.with_name(f".{self.datei.name}.weg")
        try:
            for rest in (neu, alt):
                shutil.rmtree(rest, ignore_errors=True)
            inhalt = neu / "Contents"
            (inhalt / "MacOS").mkdir(parents=True)
            (inhalt / "Resources").mkdir()
            zeichen = paket / self.system.zeichen
            if zeichen.is_file():
                shutil.copyfile(zeichen, inhalt / "Resources" / zeichen.name)
            (inhalt / "Info.plist").write_bytes(plistlib.dumps(_info(zeichen.name)))
            skript = inhalt / "MacOS" / NAME
            skript.write_text(f"#!/bin/sh\n# {NAME}: startet das Programm aus seinem Paket.\n"
                              f"exec {shlex.quote(str(paket / STARTER))} --protokoll\n",
                              encoding="utf-8")
            skript.chmod(0o755)
            # Erst ganz daneben, dann an seinen Ort: bricht etwas ab, bleibt das alte heil.
            if self.datei.exists():
                self.datei.rename(alt)
            neu.rename(self.datei)
        except OSError as fehler:
            shutil.rmtree(neu, ignore_errors=True)
            raise DateiFehler(T("{datei} lässt sich nicht anlegen: "
                                "{grund}.",
                                datei=self.datei, grund=fehler.strerror or str(fehler))) from None
        shutil.rmtree(alt, ignore_errors=True)

    def loeschen(self) -> None:
        if not self.datei.exists():
            return
        try:
            shutil.rmtree(self.datei)
        except OSError as fehler:
            raise DateiFehler(T("{datei} lässt sich nicht löschen: {grund}.",
                                datei=self.datei, grund=fehler.strerror)) from None


#: Die Arten, je System eine.
ARTEN: Tuple[Type[Menue], ...] = (LinuxMenue, WindowsMenue, MacMenue)


def _info(zeichen: str) -> dict:
    """
    Was macOS ueber das Programm wissen muss (Info.plist). Eine Fassung nennt
    es nicht: der Eintrag startet das Paket, und das startet nach einem
    Update eine neuere, ohne dass der Eintrag neu geschrieben wird -- welche
    laeuft, sagt die Seite unter «Über».
    """
    return {
        "CFBundleDevelopmentRegion": "de",
        "CFBundleDisplayName": NAME,
        "CFBundleExecutable": NAME,
        "CFBundleIconFile": zeichen,
        "CFBundleIdentifier": KENNUNG,
        "CFBundleInfoDictionaryVersion": "6.0",
        "CFBundleName": NAME,
        "CFBundlePackageType": "APPL",
        "LSApplicationCategoryType": "public.app-category.productivity",
        "LSUIElement": True,
        "NSHumanReadableCopyright": BESCHREIBUNG,
    }

