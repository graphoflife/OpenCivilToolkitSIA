"""
werkzeug/systempaket.py -- das ganze Paket je System: Python, Starter, Programm.

JE SYSTEM:
Vier Pakete (:data:`SYSTEME`), je mit dem Python für ihr System
(:mod:`laufzeit`): für Linux ein tar.gz, für Windows und die beiden Arten
von Macs ein Zip -- das packen Windows und der Finder mit einem Doppelklick
aus. Jedes ist aufgebaut, wie :mod:`opencivil.programm.paketordner` es
beschreibt (:func:`inhalt`): die Starter des Systems (:func:`starter`) und
``start.py``, das sie aufrufen, aus ``werkzeug/starter/``;
``LIESMICH.txt``, der Abschnitt des Systems in der Anleitung im Notizbuch
(:mod:`liesmich`); das Zeichen für das Menü -- unter Linux das SVG der
Seite, sonst daraus gezeichnet (:mod:`zeichen`); das Python unter
``python/``; Pyodide unter ``pyodide/``; das Programm wie im Zip unter
``programm/<Fassung>/`` und ``programm/aktuell``, das es nennt;
``paket.json``, was es mitbringt (:func:`mitgebracht`). Fehlt das Python
im Vorrat, sagt der Fehler, wie man es holt -- geladen wird hier nichts.

DAS PYTHON:
Aus python-build-standalone ohne, was das Programm nie braucht
(:data:`WEG`): Dateien zum Bauen und Einbetten, Tk, pip, IDLE, Terminfo.
Das Programm selbst ist fest gebunden; ``libpython`` braucht es nicht. Im
Zip für den Mac ohne Verknüpfung: ``bin/python3`` ist dort das Programm
selbst und nicht eine Verknüpfung auf ``bin/python3.14``. Für Windows das
eingebettete Python von python.org, so wie es dort liegt.

WINDOWS:
liest Stapeldateien und Text mit CRLF am Zeilenende: die Starter ``.cmd``
und das LIESMICH bekommen es im Paket; im Repo stehen sie mit LF.

Kein fremdes Paket: ``tarfile``, ``zipfile`` und ``platform`` aus der
Standardbibliothek.
"""

from __future__ import annotations

import platform
import posixpath
import tarfile
import textwrap
import zipfile
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from typing import Dict, Iterator, Optional, Tuple

import paketinhalt  # setzt den Pfad zum Repo und zu den Werkzeugen
import laufzeit
import liesmich
import zeichen
from paketinhalt import WURZEL, Eintrag, PaketFehler
from opencivil import fassung
from opencivil.programm import NAME, paketordner, system
from opencivil.web.bruecke import fremdmarke

#: Woher die Starter und ``start.py`` kommen.
STARTER_ORDNER = WURZEL / "werkzeug" / "starter"


@dataclass(frozen=True)
class System:
    """Ein Paket: für welches System und welchen Prozessor, und wie seine Datei heisst."""

    #: Wie in :data:`laufzeit.LAUFZEITEN` und in ``paket.json``.
    schluessel: str
    #: :data:`~opencivil.programm.system.LINUX`, ``WINDOWS`` oder ``MAC``.
    welches: str
    datei: str
    #: Der Abschnitt der Anleitung «Installation», der sein LIESMICH ist.
    abschnitt: str
    #: Für wen es ist, in Worten.
    titel: str
    #: Was ``platform.machine()`` auf einem Rechner sagt, auf dem es läuft.
    maschinen: Tuple[str, ...]

    @property
    def laufzeit(self) -> laufzeit.Laufzeit:
        return laufzeit.laufzeit(self.schluessel)


SYSTEME: Dict[str, System] = {s.schluessel: s for s in (
    System("linux-x86_64", system.LINUX, "OpenCivil-Linux.tar.gz", "Linux", "Linux",
           ("x86_64",)),
    System("windows-x86_64", system.WINDOWS, "OpenCivil-Windows.zip", "Windows", "Windows",
           ("AMD64",)),
    System("mac-arm64", system.MAC, "OpenCivil-Mac.zip", "macOS", "macOS mit Apple-Chip",
           ("arm64",)),
    System("mac-x86_64", system.MAC, "OpenCivil-Mac-Intel.zip", "macOS",
           "macOS mit Intel-Prozessor", ("x86_64",)),
)}

#: Je System der Starter für den Doppelklick und der für MCP. Auf dem Mac ruft
#: der für den Doppelklick den fürs Terminal, ``OpenCivil``, wie das Programm
#: im Ordner Programme; unter Windows starten Menü und Claude das Python selbst.
DOPPELKLICK = {system.LINUX: paketordner.STARTER, system.MAC: "OpenCivil.command",
               system.WINDOWS: "OpenCivil.cmd"}
MCP = {system.LINUX: paketordner.MCP_STARTER, system.MAC: paketordner.MCP_STARTER,
       system.WINDOWS: "opencivil-mcp.cmd"}

_KURZ = paketinhalt.python_kurz()

#: Was vom Python aus python-build-standalone wegfällt, vom Ordner ``python/``
#: aus: was das Programm nie braucht (Dateikopf).
WEG = ("include/", "share/", "lib/pkgconfig/", "lib/libpython3", "lib/libtcl", "lib/itcl",
       "lib/tcl", "lib/tk", "lib/thread", f"lib/python{_KURZ}/site-packages/pip",
       f"lib/python{_KURZ}/ensurepip/", f"lib/python{_KURZ}/idlelib/",
       f"lib/python{_KURZ}/tkinter/", f"lib/python{_KURZ}/turtledemo/",
       f"lib/python{_KURZ}/lib-dynload/_tkinter.", f"lib/python{_KURZ}/config-{_KURZ}-",
       "bin/idle3", "bin/pip", "bin/pydoc3", "bin/python3-config", f"bin/python{_KURZ}-config")


def starter(welches: str) -> Tuple[str, ...]:
    """Die Starter im Paket für ``welches``, sortiert: für den Doppelklick, für MCP, und was sie rufen."""
    return tuple(sorted({DOPPELKLICK[welches], MCP[welches], *(
        (paketordner.STARTER,) if welches == system.MAC else ())}))


def hier() -> Optional[System]:
    """Das Paket, das auf diesem Rechner läuft -- ``None``, wo keines."""
    welches, maschine = system.welches(), platform.machine()
    return next((s for s in SYSTEME.values() if s.welches == welches and maschine in s.maschinen),
                None)


def nach_datei(name: str) -> System:
    """Das System des Pakets mit dem Dateinamen ``name``."""
    for art in SYSTEME.values():
        if art.datei == name:
            return art
    raise PaketFehler(f"«{name}» ist kein Paket; es gibt "
                      f"{', '.join(s.datei for s in SYSTEME.values())}.")


def packen(art: System, ziel: Path, wurzel: Path = WURZEL, vorrat: Optional[Path] = None) -> Path:
    """
    Schreibt das Paket für ``art`` nach ``ziel``, die Prüfsummen daneben, und
    gibt es zurück. Das Python kommt aus dem Archiv in ``vorrat``, sonst aus
    dem Vorrat von :mod:`laufzeit`.
    """
    eintraege = inhalt(art, wurzel, vorrat)
    ziel.mkdir(parents=True, exist_ok=True)
    pfad = ziel / art.datei
    if pfad.name.endswith(".zip"):
        paketinhalt.zip_schreiben(pfad, eintraege)
    else:
        paketinhalt.tar_schreiben(pfad, eintraege)
    paketinhalt.summen(ziel)
    return pfad


def inhalt(art: System, wurzel: Path = WURZEL, vorrat: Optional[Path] = None) -> Dict[str, Eintrag]:
    """Was im Paket für ``art`` liegt, vom Ordner :data:`~paketordner.OBEN` aus (Dateikopf)."""
    try:
        archiv = laufzeit.archiv(art.schluessel, vorrat)
    except laufzeit.LaufzeitFehler as fehler:
        raise PaketFehler(str(fehler)) from None
    if archiv is None:
        raise PaketFehler(f"Das Python für {art.titel} liegt nicht im Vorrat: zuerst "
                          f"'python3 werkzeug/laufzeit.py holen --system {art.schluessel}'.")
    crlf = art.welches == system.WINDOWS
    eintraege: Dict[str, Eintrag] = {f"python/{name}": eintrag
                                     for name, eintrag in _python(archiv, art)}
    for python in (paketordner.PYTHON[art.welches],
                   *((paketordner.PYTHON_OHNE_KONSOLE,) if crlf else ())):
        if python not in eintraege:
            raise PaketFehler(f"In {archiv.name} liegt kein {python}: die Starter rufen es.")
    for name, daten in paketinhalt.pyodide(wurzel).items():
        eintraege[f"{paketordner.PYODIDE}/{name}"] = (0o644, daten, "")
    nummer = paketordner.ordnername(fassung.FASSUNG)
    for name, daten in paketinhalt.programm(wurzel).items():
        eintraege[f"{paketordner.PROGRAMM}/{nummer}/{name}"] = (0o644, daten, "")
    # Wer ein neues Paket über ein altes auspackt, startet so das neue -- auch
    # wenn im alten ein Update oder «zurück» eine andere Fassung gewählt hatte.
    eintraege[f"{paketordner.PROGRAMM}/{paketordner.AKTUELL}"] = (0o644, f"{nummer}\n".encode(), "")
    for name in starter(art.welches):
        daten = (STARTER_ORDNER / name).read_bytes()
        eintraege[name] = (0o644, _crlf(daten), "") if crlf else (0o755, daten, "")
    eintraege[paketordner.START] = (0o644, (STARTER_ORDNER / paketordner.START).read_bytes(), "")
    text = _liesmich(art, wurzel).encode("utf-8")
    eintraege["LIESMICH.txt"] = (0o644, _crlf(text) if crlf else text, "")
    eintraege[paketordner.ZEICHEN[art.welches]] = (0o644, _zeichen(art, wurzel), "")
    eintraege[paketordner.MITGEBRACHT] = (0o644, paketinhalt.als_json(mitgebracht(art, wurzel)), "")
    return eintraege


def mitgebracht(art: System, wurzel: Path = WURZEL) -> Dict[str, str]:
    """Was das Paket mitbringt (:data:`paketordner.MITGEBRACHT`): System, Python und Pyodide."""
    return {"system": art.schluessel, "python": art.laufzeit.python,
            "pyodide": fremdmarke(wurzel / paketinhalt.PYODIDE)}


def _crlf(daten: bytes) -> bytes:
    return daten.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")


def _zeichen(art: System, wurzel: Path) -> bytes:
    """Das Zeichen für das Menü: unter Linux das SVG der Seite, sonst daraus gezeichnet."""
    if art.welches == system.LINUX:
        return zeichen.quelle(wurzel).read_bytes()
    try:
        bild = zeichen.aus_quelle(wurzel)
    except zeichen.ZeichenFehler as fehler:
        raise PaketFehler(str(fehler)) from None
    return zeichen.ico(bild) if art.welches == system.WINDOWS else zeichen.icns(bild)


def _liesmich(art: System, wurzel: Path) -> str:
    """
    Das LIESMICH des Pakets: der Abschnitt seines Systems in der Anleitung
    im Notizbuch und der für alle (:mod:`liesmich`), am Ende, welches
    Python im Paket ist.
    """
    lauf = art.laufzeit
    if lauf.herkunft == laufzeit.PYTHON_ORG:
        woher = f"Python {lauf.python} ist das eingebettete Python von python.org, unverändert."
    else:
        woher = (f"Python {lauf.python} stammt aus {lauf.herkunft}, ohne pip, Tk und die "
                 f"Dateien zum Bauen.")
    schluss = textwrap.fill(f"{woher} Die Lizenz des Werkzeugs steht in der Datei LICENSE jeder "
                            f"Fassung unter {paketordner.PROGRAMM}/.", width=76)
    try:
        return liesmich.als_text(liesmich.lesen(wurzel), (art.abschnitt, liesmich.GEMEINSAM),
                                 f"{NAME} für {art.titel}", schluss)
    except liesmich.LiesmichFehler as fehler:
        raise PaketFehler(str(fehler)) from None


# ===========================================================================
# Das Python
# ===========================================================================

def _python(archiv: Path, art: System) -> Iterator[Tuple[str, Eintrag]]:
    """Das Python aus dem Archiv, mit Namen vom Ordner ``python/`` aus, sortiert."""
    if archiv.name.endswith(".zip"):
        gefunden = _aus_zip(archiv)
    else:
        gefunden = _aus_tar(archiv)
        if art.datei.endswith(".zip"):
            gefunden = _ohne_verknuepfung(gefunden, archiv)
    yield from sorted(gefunden.items())


def _aus_zip(archiv: Path) -> Dict[str, Eintrag]:
    """Das eingebettete Python von python.org: alles, wie es im Zip liegt."""
    gefunden: Dict[str, Eintrag] = {}
    with zipfile.ZipFile(archiv) as quelle:
        for info in quelle.infolist():
            teile = PurePosixPath(info.filename).parts
            if (not teile or ".." in teile or info.filename.startswith("/")
                    or any(z in info.filename for z in "\\:")):
                raise PaketFehler(f"{archiv.name}: {info.filename!r} gehört nicht ins Python.")
            if not info.is_dir():
                gefunden[info.filename] = (0o644, quelle.read(info), "")
    return gefunden


def _aus_tar(archiv: Path) -> Dict[str, Eintrag]:
    """
    Das Python aus python-build-standalone, ohne :data:`WEG`. Was nicht dorthin
    gehört -- ein Pfad hinaus, eine Verknüpfung ins Leere oder hinaus,
    etwas anderes als Datei, Ordner oder Verknüpfung --, bricht ab.
    """
    gefunden: Dict[str, Eintrag] = {}
    with tarfile.open(archiv, "r:gz") as quelle:
        for teil in quelle:
            teile = PurePosixPath(teil.name).parts
            if not teile or teile[0] != "python" or ".." in teile or teil.name.startswith("/"):
                raise PaketFehler(f"{archiv.name}: {teil.name!r} liegt nicht unter python/.")
            name = "/".join(teile[1:])
            if teil.isdir() or not name or name.startswith(WEG):
                continue
            if teil.issym():
                ziel = posixpath.normpath(posixpath.join(posixpath.dirname(name), teil.linkname))
                if teil.linkname.startswith("/") or ziel == ".." or ziel.startswith("../"):
                    raise PaketFehler(f"{archiv.name}: {name} zeigt hinaus, auf {teil.linkname}.")
                gefunden[name] = (0o777, b"", teil.linkname)
            elif teil.isfile():
                inhalt_ = quelle.extractfile(teil).read()
                gefunden[name] = (0o755 if teil.mode & 0o111 else 0o644, inhalt_, "")
            else:
                raise PaketFehler(f"{archiv.name}: {name} ist weder Datei noch Ordner noch "
                                  f"Verknüpfung.")
    for name, (_, _, verknuepft) in gefunden.items():
        if verknuepft and posixpath.normpath(posixpath.join(posixpath.dirname(name),
                                                            verknuepft)) not in gefunden:
            raise PaketFehler(f"{archiv.name}: {name} zeigt auf {verknuepft}, das fehlt.")
    return gefunden


#: Die Verknüpfungen, die ein Zip nicht braucht: Namen für das Programm ``bin/python3.14``.
_NUR_NAMEN = ("bin/python", "bin/python3")


def _ohne_verknuepfung(gefunden: Dict[str, Eintrag], archiv: Path) -> Dict[str, Eintrag]:
    """
    Für ein Zip: ``bin/python3`` wird das Programm selbst, die Namen dafür
    fallen weg. Bleibt eine andere Verknüpfung, bricht es ab -- das Zip
    hätte sie nicht, und was sie nennt, fehlte.
    """
    programm = f"bin/python{_KURZ}"
    if gefunden.get(programm, (0, b"", "kein"))[2]:
        raise PaketFehler(f"In {archiv.name} liegt kein Programm python/{programm}.")
    ohne = {name: e for name, e in gefunden.items() if name not in (*_NUR_NAMEN, programm)}
    ohne["bin/python3"] = gefunden[programm]
    uebrig = sorted(name for name, (_, _, verknuepft) in ohne.items() if verknuepft)
    if uebrig:
        raise PaketFehler(f"{archiv.name}: {uebrig[0]} ist eine Verknüpfung – im Zip gibt es keine.")
    return ohne
