"""
werkzeug/paket.py -- das Programm als Zip, das Paket für Linux, mit Prüfsummen.

    python3 werkzeug/paket.py                       # dist/OpenCivil-Programm.zip und dist/SHA256SUMS
    python3 werkzeug/paket.py --linux               # dazu dist/OpenCivil-Linux.tar.gz
    python3 werkzeug/paket.py --ziel paket --linux --pruefen

WAS HINEINKOMMT:
Was das Werkzeug auf dem eigenen Rechner braucht (:data:`INHALT`): den
Kern, die Oberfläche, das Notizbuch für Formelsammlung und Dokumentation,
``start_ui.py``, den Zugang für MCP, die Beispiele für die Bibliothek und
die Lizenz. Je Datei, wie Git sie kennt: was ``.gitignore`` ausnimmt --
Protokolle, Berichte, was Python ablegt --, kommt nicht hinein, auch wenn
es daliegt. Nicht hinein kommen die Tests und die Werkzeuge und die
Arbeitsdateien von Obsidian (:data:`OHNE`). Alles liegt im Zip in einem
Ordner, :data:`OBEN`, dazu ``fassung.json``: was diese Fassung braucht
(:func:`braucht`).

DAS ZIP IST DAS UPDATE:
Pyodide kommt nicht ins Zip, nur ins ganze Paket, wie das Python (Benutzer,
2026-12-04): es ist 21 von 29 MB der Oberfläche und ändert sich selten. Das
Paket der Kernquellen kommt mit -- die App «Python» rechnet immer im
Browser, auch neben dem lokalen Server (``web/js/konsole.js``), mit dem
Pyodide des Pakets. Was ein Update holt, ist darum knapp 7 MB gross;
braucht eine Fassung ein anderes Pyodide oder Python, sagt es
``fassung.json``, und es braucht das ganze Paket neu.

BYTE FÜR BYTE GLEICH:
Dieselben Dateien geben dasselbe Zip: sortiert, mit fester Zeit und
festen Rechten. Wer es aus derselben Marke neu baut, bekommt dieselbe
Prüfsumme -- mit den Zeilenenden, wie sie im Repo stehen, und mit
derselben zlib: eine andere Bibliothek packt anders.

PRÜFEN:
``--pruefen`` packt das Zip in einem leeren Ordner aus und startet dort,
was ein Benutzer startet: die Oberfläche mit ``start_ui.py`` -- die Seite
geht auf, jede Datei, die sie zum Starten braucht, ist da
(:func:`opencivil.web.bruecke.vorrat`), das Beispiel rechnet -- und den
Zugang für MCP, der sich mit Namen und Fassung meldet. Beide laufen aus
dem ausgepackten Ordner, nicht aus dem Repo: fehlt dem Paket eine Datei,
fällt es hier auf und nicht erst bei dem, der es geladen hat.

DAS PAKET FÜR LINUX:
Alles, was es auf einem Rechner ohne Python braucht, in einem Ordner
:data:`OBEN` (:func:`packen_linux`), so aufgebaut, wie
:mod:`opencivil.programm.paketordner` es beschreibt: die Starter
``OpenCivil`` und ``opencivil-mcp`` und ``start.py``, das sie aufrufen, aus
``werkzeug/starter/``; ``LIESMICH.txt``, der Abschnitt «Linux» der Anleitung
im Notizbuch (:mod:`liesmich`); das Zeichen für das Menü; das Python aus
dem geprüften Archiv im Vorrat (:mod:`laufzeit`), ohne was das Programm nie
braucht (:data:`WEG`); Pyodide unter ``pyodide/``; das Programm wie im Zip
unter ``programm/<Fassung>/``, und ``programm/aktuell``, das es nennt;
``paket.json``, was es mitbringt
(:func:`mitgebracht`). Fehlt das Python im Vorrat, sagt der Fehler, wie man
es holt -- geladen wird hier nichts. Byte für Byte
gleich wie das Zip: sortiert, mit fester Zeit, Besitzer 0, festen Rechten,
gzip ohne Namen und Zeit. ``--pruefen`` packt es in einem leeren Ordner aus
und startet die Starter, wie ein Benutzer: das Programm ohne Fenster in
einem leeren Benutzerordner -- die Seite geht auf, das Beispiel rechnet,
der Arbeitsstand liegt in den Dokumenten dieses Benutzers, es erkennt sein
Paket und trägt sich ins Menü dieses Benutzers ein, es endet sauber --,
den Zugang für MCP aus einem anderen Ordner; das Python nennt seine
Fassung.

Kein fremdes Paket: ``zipfile``, ``tarfile``, ``gzip``, ``hashlib``,
``subprocess`` und ``urllib`` aus der Standardbibliothek, dazu ``git``.
"""

from __future__ import annotations

import argparse
import gzip
import hashlib
import io
import json
import os
import posixpath
import re
import signal
import socket
import subprocess
import sys
import tarfile
import tempfile
import time
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path, PurePosixPath
from typing import Any, Dict, Iterator, List, Optional, Tuple

WURZEL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WURZEL))
# Die anderen Werkzeuge, nach allem anderen: keines verdeckt so ein Modul.
sys.path.append(str(WURZEL / "werkzeug"))

import laufzeit  # noqa: E402 -- erst nach dem Pfad
import liesmich  # noqa: E402
from opencivil import fassung  # noqa: E402
from opencivil.programm import NAME, merken, paketordner  # noqa: E402
from opencivil.programm import menue as programm_menue  # noqa: E402
from opencivil.programm.paketordner import OBEN, SUMMEN, ZIP  # noqa: E402
from opencivil.projekt.datenfassung import DATENFASSUNG  # noqa: E402
from opencivil.web.bruecke import fremdmarke  # noqa: E402

#: Was ins Paket kommt, vom Projektverzeichnis aus: ganze Ordner und einzelne Dateien.
INHALT = ("opencivil", "web", "notizbuch", "index.html", "start_ui.py", ".mcp.json",
          "demo_material.py", "demo_nachweis.py", "LICENSE", "README.md")

#: Was in diesen Ordnern nicht hineinkommt: die Einstellungen von Obsidian.
OHNE = ("notizbuch/.obsidian/",)

#: Wo Pyodide im Repo liegt: es kommt nur ins ganze Paket, nicht ins Zip.
PYODIDE = f"{paketordner.PYODIDE_ADRESSE}/"

#: Die Zeit jeder Datei im Zip -- die früheste, die das Format kennt.
ZEIT = (1980, 1, 1, 0, 0, 0)

#: Das Paket für Linux, und für welches System sein Python ist (:data:`laufzeit.LAUFZEITEN`).
LINUX = "OpenCivil-Linux.tar.gz"
SYSTEM = "linux-x86_64"

#: Woher Starter und ``start.py`` des Pakets kommen; die Starter sind
#: ausführbar. Wie sie heissen und wo das Programm neben ihnen liegt, weiss das
#: Programm selbst: daran erkennt es sein Paket (:func:`paketordner.paket`).
LINUX_DATEIEN = WURZEL / "werkzeug" / "starter"
STARTER = (paketordner.STARTER, paketordner.MCP_STARTER)

#: Die Zeit jeder Datei im Paket für Linux: dieselbe wie im Zip, 1980-01-01.
TAR_ZEIT = 315532800

#: Python, Hauptfassung: der Ordner seiner Bibliothek heisst danach.
_KURZ = ".".join(laufzeit.laufzeit(SYSTEM).python.split(".")[:2])

#: Was vom Python wegfällt, vom Ordner ``python/`` aus: was das Programm nie
#: braucht -- Dateien zum Bauen und Einbetten, Tk, pip, IDLE, Terminfo. Das
#: Programm selbst ist fest gebunden; ``libpython`` braucht es nicht.
WEG = ("include/", "share/", "lib/pkgconfig/", "lib/libpython3", "lib/libtcl", "lib/itcl",
       "lib/tcl", "lib/tk", "lib/thread", f"lib/python{_KURZ}/site-packages/pip",
       f"lib/python{_KURZ}/ensurepip/", f"lib/python{_KURZ}/idlelib/",
       f"lib/python{_KURZ}/tkinter/", f"lib/python{_KURZ}/turtledemo/",
       f"lib/python{_KURZ}/lib-dynload/_tkinter.", f"lib/python{_KURZ}/config-{_KURZ}-",
       "bin/idle3", "bin/pip", "bin/pydoc3", "bin/python3-config", f"bin/python{_KURZ}-config")

#: So lange darf die Oberfläche zum Starten brauchen, so lange eine Anfrage.
START_S = 60.0
ANFRAGE_S = 120.0

#: Die Adresse, die ``start_ui.py`` schreibt, sobald die Oberfläche ihren Port hat -- ohne
#: die Wörter davor: deren Umlaute kämen auf einem Rechner mit anderer Kodierung anders an.
LAEUFT = re.compile(r"http://[^\s/]+")


class PaketFehler(Exception):
    """Das Paket ist nicht, was es sein soll -- mit dem Satz, der sagt, was fehlt."""


def dateien(wurzel: Path = WURZEL) -> List[str]:
    """
    Was ins Paket kommt, als Pfade vom Projektverzeichnis aus, sortiert: die
    Dateien unter :data:`INHALT`, die Git kennt oder die neu und nicht
    ausgenommen sind -- was ``.gitignore`` ausnimmt, nicht.
    """
    for name in INHALT:
        if not (wurzel / name).exists():
            raise PaketFehler(f"«{name}» fehlt in {wurzel}.")
    lauf = subprocess.run(["git", "-C", str(wurzel), "ls-files", "-z", "--cached", "--others",
                           "--exclude-standard", "--", *INHALT], capture_output=True)
    if lauf.returncode != 0:
        raise PaketFehler(f"Git kennt die Dateien in {wurzel} nicht: "
                          f"{lauf.stderr.decode('utf-8', 'replace').strip()}")
    return sorted({d for d in lauf.stdout.decode("utf-8").split("\0")
                   if d and not d.startswith(OHNE) and (wurzel / d).is_file()})


def programm(wurzel: Path = WURZEL) -> Dict[str, bytes]:
    """
    Das Programm, wie es ins Zip und unter ``programm/<Fassung>/`` ins Paket
    kommt: die :func:`dateien` ohne Pyodide, dazu ``fassung.json``
    (:func:`braucht`) -- Pfad -> Inhalt, sortiert.
    """
    inhalt = {name: (wurzel / name).read_bytes() for name in dateien(wurzel)
              if not name.startswith(PYODIDE)}
    inhalt[paketordner.BRAUCHT] = _json(braucht(wurzel))
    return dict(sorted(inhalt.items()))


def braucht(wurzel: Path = WURZEL) -> Dict[str, Any]:
    """
    Was die Fassung braucht (:data:`paketordner.BRAUCHT`): ihre Nummer und
    Datenfassung, die Hauptfassung des Python und die Marke des Pyodide, mit
    denen sie geprüft ist.
    """
    return {"fassung": paketordner.ordnername(fassung.FASSUNG), "datenfassung": DATENFASSUNG,
            "python": _KURZ, "pyodide": fremdmarke(wurzel / PYODIDE)}


def mitgebracht(wurzel: Path = WURZEL) -> Dict[str, Any]:
    """Was das Paket mitbringt (:data:`paketordner.MITGEBRACHT`): System, Python und Pyodide."""
    return {"system": SYSTEM, "python": laufzeit.laufzeit(SYSTEM).python,
            "pyodide": fremdmarke(wurzel / PYODIDE)}


def _json(daten: Dict[str, Any]) -> bytes:
    return merken.als_text(daten).encode("utf-8")


def packen(ziel: Path, wurzel: Path = WURZEL) -> Path:
    """Schreibt :data:`ZIP` und :data:`SUMMEN` nach ``ziel`` und gibt das Zip zurück."""
    ziel.mkdir(parents=True, exist_ok=True)
    zip_pfad = ziel / ZIP
    with zipfile.ZipFile(zip_pfad, "w") as archiv:
        for name, inhalt in programm(wurzel).items():
            info = zipfile.ZipInfo(f"{OBEN}/{name}", ZEIT)
            info.create_system = 3                # Unix: dann gelten die Rechte darunter
            info.external_attr = 0o100644 << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            archiv.writestr(info, inhalt, compresslevel=9)
    summen(ziel)
    return zip_pfad


def summen(ziel: Path) -> None:
    """Schreibt :data:`SUMMEN` für die Pakete, die in ``ziel`` liegen -- Zip und Linux."""
    (ziel / SUMMEN).write_text("".join(f"{pruefsumme(ziel / name)}  {name}\n"
                                       for name in (ZIP, LINUX) if (ziel / name).is_file()),
                               encoding="utf-8")


def pruefsumme(pfad: Path) -> str:
    """SHA-256 über die Datei, wie ``sha256sum`` sie schreibt."""
    summe = hashlib.sha256()
    with open(pfad, "rb") as datei:
        for stueck in iter(lambda: datei.read(1 << 20), b""):
            summe.update(stueck)
    return summe.hexdigest()


def pruefen(zip_pfad: Path) -> List[str]:
    """
    Prüft das Zip neben seinen Prüfsummen und startet es ausgepackt -- gibt
    zurück, was geprüft ist, Satz für Satz; was nicht stimmt, bricht mit
    :class:`PaketFehler` ab.
    """
    zip_pfad = Path(zip_pfad)
    geprueft = [_summe_pruefen(zip_pfad)]
    with tempfile.TemporaryDirectory(prefix="opencivil-paket-") as ordner:
        with zipfile.ZipFile(zip_pfad) as archiv:
            fremd = [n for n in archiv.namelist() if not n.startswith(f"{OBEN}/")]
            if fremd:
                raise PaketFehler(f"Im Zip liegt etwas ausserhalb von «{OBEN}/»: {fremd[0]}.")
            archiv.extractall(ordner)
        ausgepackt = Path(ordner) / OBEN
        geprueft.append(_braucht_pruefen(ausgepackt))
        geprueft += _oberflaeche(ausgepackt)
        geprueft += _mcp([sys.executable, "-E", "-s", "-m", "opencivil.mcp"], ausgepackt)
    return geprueft


def _braucht_pruefen(ausgepackt: Path) -> str:
    """Das ausgepackte Programm sagt, was es braucht -- wie beim Packen -- und bringt kein Pyodide mit."""
    gelesen = merken.lesen(ausgepackt / paketordner.BRAUCHT)
    if gelesen != braucht():
        raise PaketFehler(f"{paketordner.BRAUCHT} sagt {gelesen}, erwartet ist {braucht()}.")
    if (ausgepackt / PYODIDE).exists():
        raise PaketFehler(f"Im Programm liegt {PYODIDE} – das kommt nur mit dem ganzen Paket.")
    return (f"Das Programm ist Fassung {gelesen['fassung']}, ohne Pyodide, und braucht Python "
            f"{gelesen['python']}.")


def _summe_pruefen(pfad: Path) -> str:
    """Steht die Prüfsumme von ``pfad`` in :data:`SUMMEN` daneben? Sonst :class:`PaketFehler`."""
    erwartet = f"{pruefsumme(pfad)}  {pfad.name}"
    liste = pfad.with_name(SUMMEN)
    if not liste.is_file() or erwartet not in liste.read_text(encoding="utf-8").splitlines():
        raise PaketFehler(f"{liste.name} nennt nicht die Prüfsumme von {pfad.name}.")
    return f"Prüfsumme von {pfad.name} stimmt."


def _umgebung() -> dict:
    """Ohne PYTHONPATH und Ähnliches: das ausgepackte Programm soll nur sich selbst finden."""
    return {k: v for k, v in os.environ.items() if not k.startswith("PYTHON")}


def _freier_port() -> int:
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        return probe.getsockname()[1]


def _oberflaeche(programm: Path) -> List[str]:
    """
    Startet ``start_ui.py`` im ausgepackten Programm und fragt die Adresse,
    die es nennt. Was nicht antwortet, wie es soll, bricht ab, mit dem, was
    die Oberfläche geschrieben hat.
    """
    with tempfile.TemporaryDirectory(prefix="opencivil-protokoll-") as ordner:
        protokoll = Path(ordner) / "oberflaeche.txt"
        with open(protokoll, "wb") as ausgabe:
            server = subprocess.Popen(
                [sys.executable, "-E", "-s", "-u", "start_ui.py", "--kein-browser",
                 "--port", str(_freier_port())],
                cwd=programm, env=_umgebung(), stdout=ausgabe, stderr=subprocess.STDOUT)
        try:
            basis = _warten(server, protokoll)
            try:
                return [_fragen(basis, ohne=PYODIDE)]
            except (PaketFehler, OSError, ValueError, KeyError, IndexError) as fehler:
                raise PaketFehler(f"Die Oberfläche antwortet nicht wie erwartet: {fehler}\n"
                                  f"Sie schrieb:\n{_gelesen(protokoll)}") from None
        finally:
            server.terminate()
            try:
                server.wait(timeout=10)
            except subprocess.TimeoutExpired:
                server.kill()
                server.wait()


def _fragen(basis: str, ohne: str = "") -> str:
    """
    Die Seite mit ihrer Fassung, jede Datei, die sie zum Starten braucht --
    ausser denen unter ``ohne`` --, das Beispiel gerechnet.
    """
    from opencivil.web import bruecke

    if b"url=web/" not in _holen(basis):
        raise PaketFehler("Die Startseite führt nicht zur Oberfläche weiter.")
    vorlage = f'<template id="fassung" data-fassung="{fassung.FASSUNG or ""}">'
    if vorlage.encode("utf-8") not in _holen(urllib.parse.urljoin(basis, "web/")):
        raise PaketFehler("Die Oberfläche trägt nicht die Fassung des Kerns.")
    vorrat = bruecke.vorrat()
    noetig = [pfad for pfad in [*vorrat["seiten"], *vorrat["dateien"],
                                *(datei for ordner in vorrat["fremd"].values()
                                  for datei in ordner["dateien"])]
              if not (ohne and pfad.startswith(ohne))]
    for pfad in noetig:
        _holen(urllib.parse.urljoin(basis, pfad))
    mappe = json.loads(_holen(urllib.parse.urljoin(basis, "api/beispiel")))["mappe"]
    urteile = json.loads(_holen(urllib.parse.urljoin(basis, "api/rechnen"),
                                {"projekt": mappe["projekte"][0]})).get("urteile")
    if not urteile:
        raise PaketFehler("Das Beispiel rechnet, führt aber keinen Nachweis.")
    return (f"Die Oberfläche startet: Seite, Fassung, {len(noetig)} Dateien zum Starten, "
            f"Beispiel, {len(urteile)} Urteile.")


def _warten(server: subprocess.Popen, protokoll: Path) -> str:
    """
    Wartet, bis die Oberfläche schreibt, wo sie läuft, und gibt die Adresse
    mit «/» am Ende zurück. Gefragt wird so nur sie: lauscht am Port schon
    ein anderer Server, startet sie nicht, und das fällt hier auf.
    """
    ende = time.monotonic() + START_S
    while True:
        treffer = LAEUFT.search(_gelesen(protokoll))
        if treffer:
            return f"{treffer.group()}/"
        if server.poll() is not None or time.monotonic() > ende:
            raise PaketFehler(f"Die Oberfläche startet nicht:\n{_gelesen(protokoll)}")
        time.sleep(0.2)


def _gelesen(protokoll: Path) -> str:
    """Was die Oberfläche bisher geschrieben hat."""
    return protokoll.read_bytes().decode("utf-8", "replace").strip()


def _holen(adresse: str, rumpf: Any = None) -> bytes:
    """GET, mit Rumpf POST als JSON; was nicht 200 ist, bricht ab und nennt die Adresse."""
    anfrage = urllib.request.Request(
        adresse, method="GET" if rumpf is None else "POST",
        data=None if rumpf is None else json.dumps(rumpf).encode("utf-8"),
        headers={} if rumpf is None else {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(anfrage, timeout=ANFRAGE_S) as antwort:
            return antwort.read()
    except OSError as fehler:
        raise PaketFehler(f"{adresse}: {fehler}") from None


def _mcp(befehl: List[str], ordner: Path, umgebung: Optional[dict] = None) -> List[str]:
    """Der Zugang für MCP, gestartet mit ``befehl`` in ``ordner``: ``initialize`` und die Werkzeuge."""
    nachrichten = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize",
         "params": {"protocolVersion": "2025-06-18", "capabilities": {},
                    "clientInfo": {"name": "paket", "version": "0"}}},
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
    ]
    try:
        lauf = subprocess.run(
            befehl, cwd=ordner, env=umgebung or _umgebung(),
            input="".join(json.dumps(n) + "\n" for n in nachrichten),
            capture_output=True, text=True, encoding="utf-8", timeout=ANFRAGE_S)
    except subprocess.TimeoutExpired:
        raise PaketFehler(f"Der Zugang für MCP antwortet nicht in {ANFRAGE_S:.0f} s.") from None
    try:
        antworten = {a["id"]: a for a in map(json.loads, lauf.stdout.splitlines())}
        info = antworten[1]["result"]["serverInfo"]
        werkzeuge = antworten[2]["result"]["tools"]
    except (KeyError, ValueError) as fehler:
        raise PaketFehler(f"Der Zugang für MCP antwortet nicht wie erwartet ({fehler}):\n"
                          f"{lauf.stdout.strip()}\n{lauf.stderr.strip()}") from None
    if info.get("version") != (fassung.FASSUNG or "0"):
        raise PaketFehler(f"Der Zugang für MCP nennt die Fassung «{info.get('version')}».")
    if not werkzeuge:
        raise PaketFehler("Der Zugang für MCP nennt keine Werkzeuge.")
    return [f"Der Zugang für MCP meldet sich als «{info['name']}», Fassung "
            f"{info['version']}, mit {len(werkzeuge)} Werkzeugen."]


# ===========================================================================
# Das Paket für Linux
# ===========================================================================

#: Ein Eintrag im Paket: Rechte, Inhalt und, bei einer Verknüpfung, wohin sie zeigt.
Eintrag = Tuple[int, bytes, str]


def packen_linux(ziel: Path, wurzel: Path = WURZEL, vorrat: Optional[Path] = None) -> Path:
    """
    Schreibt :data:`LINUX` nach ``ziel``, :data:`SUMMEN` daneben, und gibt das
    Paket zurück. Das Python kommt aus dem Archiv in ``vorrat``, sonst aus
    dem Vorrat von :mod:`laufzeit`.
    """
    python = laufzeit.laufzeit(SYSTEM).python
    try:
        archiv = laufzeit.archiv(SYSTEM, vorrat)
    except laufzeit.LaufzeitFehler as fehler:
        raise PaketFehler(str(fehler)) from None
    if archiv is None:
        raise PaketFehler(f"Das Python für {SYSTEM} liegt nicht im Vorrat: zuerst "
                          f"'python3 werkzeug/laufzeit.py holen'.")
    eintraege: Dict[str, Eintrag] = {f"python/{name}": eintrag
                                     for name, eintrag in _python(archiv)}
    for name in dateien(wurzel):
        if name.startswith(PYODIDE):
            eintraege[f"{paketordner.PYODIDE}/{name[len(PYODIDE):]}"] = (
                0o644, (wurzel / name).read_bytes(), "")
    nummer = paketordner.ordnername(fassung.FASSUNG)
    for name, inhalt in programm(wurzel).items():
        eintraege[f"{paketordner.PROGRAMM}/{nummer}/{name}"] = (0o644, inhalt, "")
    # Wer ein neues Paket über ein altes auspackt, startet so das neue -- auch
    # wenn im alten ein Update oder «zurück» eine andere Fassung gewählt hatte.
    eintraege[f"{paketordner.PROGRAMM}/{paketordner.AKTUELL}"] = (0o644, f"{nummer}\n".encode(), "")
    for name in (*STARTER, "start.py"):
        eintraege[name] = (0o755 if name in STARTER else 0o644,
                           (LINUX_DATEIEN / name).read_bytes(), "")
    eintraege["LIESMICH.txt"] = (0o644, _liesmich(wurzel, "Linux", python).encode("utf-8"), "")
    eintraege[paketordner.ZEICHEN["linux"]] = (0o644, (wurzel / "web" / "favicon.svg").read_bytes(), "")
    eintraege[paketordner.MITGEBRACHT] = (0o644, _json(mitgebracht(wurzel)), "")

    ziel.mkdir(parents=True, exist_ok=True)
    pfad = ziel / LINUX
    _tar_schreiben(pfad, eintraege)
    summen(ziel)
    return pfad


def _python(archiv: Path) -> Iterator[Tuple[str, Eintrag]]:
    """
    Das Python aus dem Archiv, ohne :data:`WEG`, mit Namen vom Ordner
    ``python/`` aus. Was nicht dorthin gehört -- ein Pfad hinaus, eine
    Verknüpfung ins Leere oder hinaus, etwas anderes als Datei, Ordner oder
    Verknüpfung --, bricht ab.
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
                inhalt = quelle.extractfile(teil).read()
                gefunden[name] = (0o755 if teil.mode & 0o111 else 0o644, inhalt, "")
            else:
                raise PaketFehler(f"{archiv.name}: {name} ist weder Datei noch Ordner noch "
                                  f"Verknüpfung.")
    for name, (_, _, verknuepft) in gefunden.items():
        if verknuepft and posixpath.normpath(posixpath.join(posixpath.dirname(name),
                                                            verknuepft)) not in gefunden:
            raise PaketFehler(f"{archiv.name}: {name} zeigt auf {verknuepft}, das fehlt.")
    if "bin/python3" not in gefunden:
        raise PaketFehler(f"In {archiv.name} liegt kein python/bin/python3.")
    yield from sorted(gefunden.items())


def _liesmich(wurzel: Path, system: str, python: str) -> str:
    """
    Das LIESMICH des Pakets für ``system``: sein Abschnitt der Anleitung im
    Notizbuch (:mod:`liesmich`), am Ende, welches Python im Paket ist.
    """
    schluss = (f"Python {python} stammt aus python-build-standalone (Astral), ohne pip,\n"
               f"Tk und die Dateien zum Bauen. Die Lizenz des Werkzeugs steht in der Datei\n"
               f"LICENSE jeder Fassung unter {paketordner.PROGRAMM}/.")
    try:
        return liesmich.als_text(liesmich.lesen(wurzel), system, f"{NAME} für {system}", schluss)
    except liesmich.LiesmichFehler as fehler:
        raise PaketFehler(str(fehler)) from None


def _tar_schreiben(pfad: Path, eintraege: Dict[str, Eintrag]) -> None:
    """Die Einträge unter :data:`OBEN`, mit ihren Ordnern, sortiert, mit fester Zeit und Besitzer 0."""
    alle: Dict[str, Optional[Eintrag]] = {f"{OBEN}/{name}": eintrag
                                          for name, eintrag in eintraege.items()}
    for name in list(alle):
        for ordner in PurePosixPath(name).parents:
            if str(ordner) != ".":
                alle.setdefault(str(ordner), None)
    with open(pfad, "wb") as roh, \
            gzip.GzipFile(filename="", mode="wb", fileobj=roh, compresslevel=9, mtime=0) as gz, \
            tarfile.open(fileobj=gz, mode="w", format=tarfile.PAX_FORMAT) as tar:
        for name in sorted(alle):
            info = tarfile.TarInfo(name)
            info.mtime = TAR_ZEIT
            eintrag = alle[name]
            if eintrag is None:
                info.type, info.mode = tarfile.DIRTYPE, 0o755
                tar.addfile(info)
                continue
            info.mode, inhalt, verknuepft = eintrag
            if verknuepft:
                info.type, info.linkname = tarfile.SYMTYPE, verknuepft
                tar.addfile(info)
            else:
                info.size = len(inhalt)
                tar.addfile(info, io.BytesIO(inhalt))


def pruefen_linux(tar_pfad: Path) -> List[str]:
    """
    Prüft das Paket für Linux neben seinen Prüfsummen und startet es
    ausgepackt, in einem leeren Benutzerordner -- gibt zurück, was geprüft
    ist; was nicht stimmt, bricht mit :class:`PaketFehler` ab.
    """
    tar_pfad = Path(tar_pfad)
    geprueft = [_summe_pruefen(tar_pfad)]
    with tempfile.TemporaryDirectory(prefix="opencivil-linux-") as ordner:
        with tarfile.open(tar_pfad, "r:gz") as tar:
            fremd = [n for n in tar.getnames() if n != OBEN and not n.startswith(f"{OBEN}/")]
            if fremd:
                raise PaketFehler(f"Im Paket liegt etwas ausserhalb von «{OBEN}/»: {fremd[0]}.")
            tar.extractall(Path(ordner) / "aus", filter="data")
        paket = Path(ordner) / "aus" / OBEN
        heim = Path(ordner) / "heim"
        heim.mkdir()
        umgebung = {**_umgebung(), "HOME": str(heim),
                    **{variable: str(heim / unter) for variable, unter in (
                        ("XDG_CONFIG_HOME", ".config"), ("XDG_STATE_HOME", ".local/state"),
                        ("XDG_DATA_HOME", ".local/share"), ("XDG_CACHE_HOME", ".cache"))}}
        geprueft.append(_python_im_paket(paket, umgebung))
        geprueft += _programm(paket, heim, umgebung)
        geprueft += _mcp([str(paket / paketordner.MCP_STARTER)], heim, umgebung)
    return geprueft


def _python_im_paket(paket: Path, umgebung: dict) -> str:
    """Das Python des Pakets läuft und hat die Fassung aus :mod:`laufzeit`."""
    erwartet = laufzeit.laufzeit(SYSTEM).python
    lauf = subprocess.run([str(paket / "python" / "bin" / "python3"), "-I", "-c",
                           "import sys; print(sys.version.split()[0])"],
                          env=umgebung, capture_output=True, text=True, timeout=ANFRAGE_S)
    if lauf.stdout.strip() != erwartet:
        raise PaketFehler(f"Das Python im Paket ist nicht {erwartet}: "
                          f"{(lauf.stdout + lauf.stderr).strip()}")
    return f"Das Python im Paket läuft: {erwartet}."


def _programm(paket: Path, heim: Path, umgebung: dict) -> List[str]:
    """
    Startet ``OpenCivil --kein-fenster`` wie ein Benutzer, ohne Fenster: die
    Seite geht auf und rechnet, der Arbeitsstand liegt in den Dokumenten von
    ``heim``, das Programm erkennt sein Paket und trägt sich in das Menü von
    ``heim`` ein, auf SIGTERM endet es sauber.
    """
    protokoll = heim / "programm.txt"
    with open(protokoll, "wb") as ausgabe:
        prozess = subprocess.Popen(
            [str(paket / paketordner.STARTER), "--kein-fenster", "--port", str(_freier_port())],
            cwd=heim, env=umgebung, stdout=ausgabe, stderr=subprocess.STDOUT)
    try:
        basis = _warten(prozess, protokoll)
        try:
            gefragt = _fragen(basis)
            steckbrief = json.loads(_holen(urllib.parse.urljoin(basis, "programm/")))
            eingerichtet = json.loads(_holen(urllib.parse.urljoin(basis, "programm/einrichtung"),
                                             {"menue": True}))
        except (PaketFehler, OSError, ValueError, KeyError, IndexError) as fehler:
            raise PaketFehler(f"Das Programm antwortet nicht wie erwartet: {fehler}\n"
                              f"Es schrieb:\n{_gelesen(protokoll)}") from None
        erwartet = str(heim / "Documents" / "OpenCivil" / "Arbeitsstand.json")
        if steckbrief.get("arbeitsstand") != erwartet:
            raise PaketFehler(f"Der Arbeitsstand läge in {steckbrief.get('arbeitsstand')}, "
                              f"nicht in {erwartet}.")
        if eingerichtet.get("paket") != str(paket.resolve()):
            raise PaketFehler(f"Das Programm erkennt sein Paket nicht: es nennt "
                              f"{eingerichtet.get('paket')}, nicht {paket.resolve()}.")
        menue = heim / ".local" / "share" / "applications" / programm_menue.MENUEDATEI
        starter = f"TryExec={paket.resolve() / paketordner.STARTER}\n"
        if starter not in (menue.read_text(encoding="utf-8") if menue.is_file() else ""):
            raise PaketFehler(f"Im Menü steht kein Eintrag für {paket.resolve()}: {menue}.")
        prozess.send_signal(signal.SIGTERM)
        if prozess.wait(timeout=START_S) != 0:
            raise PaketFehler(f"Das Programm endet nicht sauber:\n{_gelesen(protokoll)}")
    finally:
        if prozess.poll() is None:
            prozess.kill()
            prozess.wait()
    return [gefragt.replace("Die Oberfläche startet", "Das Programm startet"),
            "Es legt den Arbeitsstand in die Dokumente des Benutzers, trägt sich auf Wunsch "
            "in sein Menü ein und endet sauber."]


def main(argumente: List[str] | None = None) -> int:
    leser = argparse.ArgumentParser(description="Das Programm als Zip, das Paket für Linux, "
                                                "mit Prüfsummen.")
    leser.add_argument("--ziel", type=Path, default=WURZEL / "dist",
                       help="wohin Pakete und Prüfsummen kommen (Vorgabe: dist/)")
    leser.add_argument("--linux", action="store_true",
                       help="dazu das Paket für Linux, mit Python und Startern")
    leser.add_argument("--pruefen", action="store_true",
                       help="danach auspacken und starten: Oberfläche und MCP")
    gelesen = leser.parse_args(argumente)
    try:
        zip_pfad = packen(gelesen.ziel)
        print(f"{zip_pfad}: {len(dateien())} Dateien, {zip_pfad.stat().st_size / 1e6:.1f} MB, "
              f"SHA-256 {pruefsumme(zip_pfad)}")
        tar_pfad = packen_linux(gelesen.ziel) if gelesen.linux else None
        if tar_pfad:
            print(f"{tar_pfad}: {tar_pfad.stat().st_size / 1e6:.1f} MB, "
                  f"SHA-256 {pruefsumme(tar_pfad)}")
        if gelesen.pruefen:
            for satz in pruefen(zip_pfad) + (pruefen_linux(tar_pfad) if tar_pfad else []):
                print(satz)
    except PaketFehler as fehler:
        print(f"Paket: {fehler}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
