"""
werkzeug/paket.py -- das Programm als Zip, mit Prüfsumme.

    python3 werkzeug/paket.py                       # dist/OpenCivil-Programm.zip und dist/SHA256SUMS
    python3 werkzeug/paket.py --ziel paket --pruefen

WAS HINEINKOMMT:
Was das Werkzeug auf dem eigenen Rechner braucht (:data:`INHALT`): den
Kern, die Oberfläche, das Notizbuch für Formelsammlung und Dokumentation,
``start_ui.py``, den Zugang für MCP, die Beispiele für die Bibliothek und
die Lizenz. Je Datei, wie Git sie kennt: was ``.gitignore`` ausnimmt --
Protokolle, Berichte, was Python ablegt --, kommt nicht hinein, auch wenn
es daliegt. Nicht hinein kommen die Tests und die Werkzeuge und die
Arbeitsdateien von Obsidian (:data:`OHNE`). Pyodide und das Paket der
Kernquellen kommen mit: die App «Python» rechnet immer im Browser, auch
neben dem lokalen Server (``web/js/konsole.js``). Alles liegt im Zip in
einem Ordner, :data:`OBEN`.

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

Kein fremdes Paket: ``zipfile``, ``hashlib``, ``subprocess`` und
``urllib`` aus der Standardbibliothek, dazu ``git``.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import socket
import subprocess
import sys
import tempfile
import time
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path
from typing import Any, List

WURZEL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WURZEL))

from opencivil import fassung  # noqa: E402 -- erst nach dem Pfad

#: Was ins Paket kommt, vom Projektverzeichnis aus: ganze Ordner und einzelne Dateien.
INHALT = ("opencivil", "web", "notizbuch", "index.html", "start_ui.py", ".mcp.json",
          "demo_material.py", "demo_nachweis.py", "LICENSE", "README.md")

#: Was in diesen Ordnern nicht hineinkommt: die Einstellungen von Obsidian.
OHNE = ("notizbuch/.obsidian/",)

#: Wie Zip und Prüfsummen heissen, und der Ordner, in dem im Zip alles liegt.
ZIP = "OpenCivil-Programm.zip"
SUMMEN = "SHA256SUMS"
OBEN = "OpenCivil"

#: Die Zeit jeder Datei im Zip -- die früheste, die das Format kennt.
ZEIT = (1980, 1, 1, 0, 0, 0)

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


def packen(ziel: Path, wurzel: Path = WURZEL) -> Path:
    """Schreibt :data:`ZIP` und :data:`SUMMEN` nach ``ziel`` und gibt das Zip zurück."""
    ziel.mkdir(parents=True, exist_ok=True)
    zip_pfad = ziel / ZIP
    with zipfile.ZipFile(zip_pfad, "w") as archiv:
        for name in dateien(wurzel):
            info = zipfile.ZipInfo(f"{OBEN}/{name}", ZEIT)
            info.create_system = 3                # Unix: dann gelten die Rechte darunter
            info.external_attr = 0o100644 << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            archiv.writestr(info, (wurzel / name).read_bytes(), compresslevel=9)
    (ziel / SUMMEN).write_text(f"{pruefsumme(zip_pfad)}  {ZIP}\n", encoding="utf-8")
    return zip_pfad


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
    erwartet = f"{pruefsumme(zip_pfad)}  {zip_pfad.name}"
    summen = zip_pfad.with_name(SUMMEN)
    if not summen.is_file() or erwartet not in summen.read_text(encoding="utf-8").splitlines():
        raise PaketFehler(f"{summen.name} nennt nicht die Prüfsumme von {zip_pfad.name}.")
    geprueft = [f"Prüfsumme von {zip_pfad.name} stimmt."]
    with tempfile.TemporaryDirectory(prefix="opencivil-paket-") as ordner:
        with zipfile.ZipFile(zip_pfad) as archiv:
            fremd = [n for n in archiv.namelist() if not n.startswith(f"{OBEN}/")]
            if fremd:
                raise PaketFehler(f"Im Zip liegt etwas ausserhalb von «{OBEN}/»: {fremd[0]}.")
            archiv.extractall(ordner)
        programm = Path(ordner) / OBEN
        geprueft += _oberflaeche(programm)
        geprueft += _mcp(programm)
    return geprueft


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
                return [_fragen(basis)]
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


def _fragen(basis: str) -> str:
    """Die Seite mit ihrer Fassung, jede Datei, die sie zum Starten braucht, das Beispiel gerechnet."""
    from opencivil.web import bruecke

    if b"url=web/" not in _holen(basis):
        raise PaketFehler("Die Startseite führt nicht zur Oberfläche weiter.")
    vorlage = f'<template id="fassung" data-fassung="{fassung.FASSUNG or ""}">'
    if vorlage.encode("utf-8") not in _holen(urllib.parse.urljoin(basis, "web/")):
        raise PaketFehler("Die Oberfläche trägt nicht die Fassung des Kerns.")
    vorrat = bruecke.vorrat()
    noetig = [*vorrat["seiten"], *vorrat["dateien"],
              *(datei for ordner in vorrat["fremd"].values() for datei in ordner["dateien"])]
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


def _mcp(programm: Path) -> List[str]:
    """Der Zugang für MCP aus dem ausgepackten Programm: ``initialize`` und die Werkzeuge."""
    nachrichten = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize",
         "params": {"protocolVersion": "2025-06-18", "capabilities": {},
                    "clientInfo": {"name": "paket", "version": "0"}}},
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
    ]
    try:
        lauf = subprocess.run(
            [sys.executable, "-E", "-s", "-m", "opencivil.mcp"], cwd=programm, env=_umgebung(),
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


def main(argumente: List[str] | None = None) -> int:
    leser = argparse.ArgumentParser(description="Das Programm als Zip, mit Prüfsumme.")
    leser.add_argument("--ziel", type=Path, default=WURZEL / "dist",
                       help="wohin Zip und Prüfsummen kommen (Vorgabe: dist/)")
    leser.add_argument("--pruefen", action="store_true",
                       help="danach auspacken und starten: Oberfläche und MCP")
    gelesen = leser.parse_args(argumente)
    try:
        zip_pfad = packen(gelesen.ziel)
        print(f"{zip_pfad}: {len(dateien())} Dateien, {zip_pfad.stat().st_size / 1e6:.1f} MB, "
              f"SHA-256 {pruefsumme(zip_pfad)}")
        if gelesen.pruefen:
            for satz in pruefen(zip_pfad):
                print(satz)
    except PaketFehler as fehler:
        print(f"Paket: {fehler}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
