"""
werkzeug/paketinhalt.py -- was in die Pakete kommt, und wie sie geschrieben werden.

Die Grundlage von :mod:`paket` (der Befehlszeile), :mod:`systempaket` (das
ganze Paket je System) und :mod:`paketprobe` (auspacken und starten).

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
``fassung.json``, und es braucht das ganze Paket neu. Das Programm ist auf
jedem System dasselbe: es braucht darum überall dasselbe Python, bis auf
die letzte Zahl (:func:`python_kurz`).

BYTE FÜR BYTE GLEICH:
Dieselben Dateien geben dasselbe Archiv (:func:`zip_schreiben`,
:func:`tar_schreiben`): sortiert, mit fester Zeit und festen Rechten, ein
Tar mit Besitzer 0 und gzip ohne Namen und Zeit. Wer es aus derselben Marke
neu baut, bekommt dieselbe Prüfsumme -- mit den Zeilenenden, wie sie im
Repo stehen, und mit derselben zlib: eine andere Bibliothek packt anders.

Kein fremdes Paket: ``zipfile``, ``tarfile``, ``gzip``, ``hashlib`` und
``subprocess`` aus der Standardbibliothek, dazu ``git``.
"""

from __future__ import annotations

import gzip
import hashlib
import io
import subprocess
import sys
import tarfile
import zipfile
from pathlib import Path, PurePosixPath
from typing import Any, Dict, List, Optional, Tuple

WURZEL = Path(__file__).resolve().parents[1]
if str(WURZEL) not in sys.path:
    sys.path.insert(0, str(WURZEL))
# Die anderen Werkzeuge, nach allem anderen: keines verdeckt so ein Modul.
if str(WURZEL / "werkzeug") not in sys.path:
    sys.path.append(str(WURZEL / "werkzeug"))

import laufzeit  # noqa: E402 -- erst nach dem Pfad
from opencivil import fassung  # noqa: E402
from opencivil.programm import merken, paketordner  # noqa: E402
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

#: Die Zeit jeder Datei im Zip -- die früheste, die das Format kennt -- und im Tar dieselbe.
ZEIT = (1980, 1, 1, 0, 0, 0)
TAR_ZEIT = 315532800

#: Ein Eintrag in einem Archiv: Rechte, Inhalt und, bei einer Verknüpfung, wohin sie zeigt.
Eintrag = Tuple[int, bytes, str]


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
    inhalt[paketordner.BRAUCHT] = als_json(braucht(wurzel))
    return dict(sorted(inhalt.items()))


def pyodide(wurzel: Path = WURZEL) -> Dict[str, bytes]:
    """Pyodide, wie es neben die Fassungen ins ganze Paket kommt: Pfad unter ``pyodide/`` -> Inhalt."""
    return {name[len(PYODIDE):]: (wurzel / name).read_bytes() for name in dateien(wurzel)
            if name.startswith(PYODIDE)}


def braucht(wurzel: Path = WURZEL) -> Dict[str, Any]:
    """
    Was die Fassung braucht (:data:`paketordner.BRAUCHT`): ihre Nummer und
    Datenfassung, die Hauptfassung des Python und die Marke des Pyodide, mit
    denen sie geprüft ist.
    """
    return {"fassung": paketordner.ordnername(fassung.FASSUNG), "datenfassung": DATENFASSUNG,
            "python": python_kurz(), "pyodide": fremdmarke(wurzel / PYODIDE)}


def python_kurz() -> str:
    """
    Die Hauptfassung des Python in den Paketen, etwa «3.14» -- in jedem
    dieselbe: das Programm ist eines für alle Systeme (Dateikopf).
    """
    kurz = sorted({".".join(lauf.python.split(".")[:2]) for lauf in laufzeit.LAUFZEITEN.values()})
    if len(kurz) != 1:
        raise PaketFehler(f"Die Pakete brächten verschiedene Python mit: {', '.join(kurz)} – "
                          f"das Programm ist aber für alle dasselbe.")
    return kurz[0]


def als_json(daten: Dict[str, Any]) -> bytes:
    return merken.als_text(daten).encode("utf-8")


def packen(ziel: Path, wurzel: Path = WURZEL) -> Path:
    """Schreibt das Programm als :data:`ZIP` nach ``ziel``, :data:`SUMMEN` daneben, und gibt es zurück."""
    ziel.mkdir(parents=True, exist_ok=True)
    pfad = ziel / ZIP
    zip_schreiben(pfad, {name: (0o644, inhalt, "") for name, inhalt in programm(wurzel).items()},
                  stufe=9)
    summen(ziel)
    return pfad


def zip_schreiben(pfad: Path, eintraege: Dict[str, Eintrag], stufe: int = 6) -> None:
    """
    Die Einträge unter :data:`OBEN` als Zip, sortiert, mit fester Zeit und
    den Rechten unter Unix -- macOS packt sie so aus. Ein Zip kennt keine
    Verknüpfung, die überall ankäme: eine bricht ab.
    """
    with zipfile.ZipFile(pfad, "w") as archiv:
        for name in sorted(eintraege):
            rechte, inhalt, verknuepft = eintraege[name]
            if verknuepft:
                raise PaketFehler(f"{name} ist eine Verknüpfung – die gibt es im Zip nicht.")
            info = zipfile.ZipInfo(f"{OBEN}/{name}", ZEIT)
            info.create_system = 3                # Unix: dann gelten die Rechte darunter
            info.external_attr = (0o100000 | rechte) << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            archiv.writestr(info, inhalt, compresslevel=stufe)


def tar_schreiben(pfad: Path, eintraege: Dict[str, Eintrag]) -> None:
    """Die Einträge unter :data:`OBEN` als tar.gz, mit ihren Ordnern, sortiert, mit fester Zeit und Besitzer 0."""
    alle: Dict[str, Optional[Eintrag]] = {f"{OBEN}/{name}": eintrag
                                          for name, eintrag in eintraege.items()}
    for name in list(alle):
        for ordner in PurePosixPath(name).parents:
            if str(ordner) != ".":
                alle.setdefault(str(ordner), None)
    with open(pfad, "wb") as roh, \
            gzip.GzipFile(filename="", mode="wb", fileobj=roh, compresslevel=6, mtime=0) as gz, \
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


def summen(ziel: Path) -> Path:
    """
    Schreibt :data:`SUMMEN` für alle Pakete, die in ``ziel`` liegen -- das
    Programm und jedes ``OpenCivil-…`` daneben --, nach Namen sortiert, wie
    ``sha256sum`` sie schreibt.
    """
    pakete = sorted(p.name for p in ziel.glob(f"{OBEN}-*")
                    if p.is_file() and p.name.endswith((".zip", ".tar.gz")))
    pfad = ziel / SUMMEN
    pfad.write_bytes("".join(f"{pruefsumme(ziel / name)}  {name}\n" for name in pakete)
                     .encode("utf-8"))
    return pfad


def pruefsumme(pfad: Path) -> str:
    """SHA-256 über die Datei, wie ``sha256sum`` sie schreibt."""
    summe = hashlib.sha256()
    with open(pfad, "rb") as datei:
        for stueck in iter(lambda: datei.read(1 << 20), b""):
            summe.update(stueck)
    return summe.hexdigest()
