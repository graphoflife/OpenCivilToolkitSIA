"""
werkzeug/laufzeit.py -- das Python, das mit der App kommt.

    python3 werkzeug/laufzeit.py holen      # laden, Prüfsumme prüfen, in den Vorrat legen
    python3 werkzeug/laufzeit.py pfad       # wo das geprüfte Archiv liegt -- lädt nichts

WOHER:
Aus python-build-standalone (Astral), der üblichen Quelle für ein
mitgeliefertes Python: das Paket «install_only_stripped», ohne die Angaben
für einen Debugger. Datei, Adresse und Prüfsumme stehen hier fest
(:data:`LAUFZEITEN`). Der Benutzer hat den Download am 2026-12-04 erlaubt,
Datei für Datei: einmal auf seinen Rechner und bei jeder Freigabe auf den
Linux-Rechner von GitHub, der das Paket baut. Ein neues Python ist ein
neuer Eintrag hier -- und braucht eine neue Erlaubnis.

WOHIN:
In einen Vorrat ausserhalb des Repos (:func:`vorrat`), nie ins Repo. Was
die Prüfsumme nicht trifft, wird gelöscht und nicht benutzt; geladen wird
nur mit ``holen``, kein Test lädt etwas.

Kein fremdes Paket: ``urllib``, ``hashlib`` und ``tarfile`` aus der
Standardbibliothek.
"""

from __future__ import annotations

import argparse
import hashlib
import os
import sys
import tarfile
import tempfile
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional

WURZEL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WURZEL))

from opencivil.programm.pfade import xdg  # noqa: E402 -- erst nach dem Pfad


@dataclass(frozen=True)
class Laufzeit:
    """Ein Python für ein System: welche Datei, woher, mit welcher Prüfsumme."""

    python: str
    datei: str
    adresse: str
    sha256: str
    groesse_mb: float


#: Je System das erlaubte Python. Die Schlüssel sind die des Pakets
#: (``OpenCivil-Linux.tar.gz`` und später Windows und Mac).
LAUFZEITEN: Dict[str, Laufzeit] = {
    "linux-x86_64": Laufzeit(
        python="3.14.10",
        datei="cpython-3.14.10+20261201-x86_64-unknown-linux-gnu-install_only_stripped.tar.gz",
        adresse="https://github.com/astral-sh/python-build-standalone/releases/download/20261201/"
                "cpython-3.14.10%2B20261201-x86_64-unknown-linux-gnu-install_only_stripped.tar.gz",
        sha256="5fb0ad8fb10728de5e0edc7d70b816263cbeed6760cea9d0bcd9846fd2039589",
        groesse_mb=36.9,
    ),
}

#: So lange darf der Download dauern, bevor er abbricht.
LADEN_S = 300.0


class LaufzeitFehler(Exception):
    """Das Python ist nicht da oder nicht das erlaubte -- mit dem Satz, der es sagt."""


def vorrat() -> Path:
    """Wo geladene Pythons liegen: ``$XDG_CACHE_HOME/opencivil-bau``, sonst ``~/.cache/…``."""
    return xdg("XDG_CACHE_HOME", ".cache") / "opencivil-bau"


def laufzeit(system: str) -> Laufzeit:
    try:
        return LAUFZEITEN[system]
    except KeyError:
        raise LaufzeitFehler(f"Für «{system}» ist kein Python hinterlegt; es gibt "
                             f"{', '.join(sorted(LAUFZEITEN))}.") from None


def pruefsumme(pfad: Path) -> str:
    summe = hashlib.sha256()
    with open(pfad, "rb") as datei:
        for stueck in iter(lambda: datei.read(1 << 20), b""):
            summe.update(stueck)
    return summe.hexdigest()


def archiv(system: str, ordner: Optional[Path] = None) -> Optional[Path]:
    """Das geprüfte Archiv im Vorrat -- ``None``, wenn es fehlt. Lädt nichts."""
    eintrag = laufzeit(system)
    pfad = (ordner or vorrat()) / eintrag.datei
    if not pfad.is_file():
        return None
    if pruefsumme(pfad) != eintrag.sha256:
        pfad.unlink()
        raise LaufzeitFehler(f"{pfad.name} im Vorrat hatte nicht die erlaubte Prüfsumme und "
                             "ist gelöscht; «holen» lädt es neu.")
    return pfad


def holen(system: str, ordner: Optional[Path] = None) -> Path:
    """
    Lädt das Python für ``system`` in den Vorrat, wenn es noch nicht dort
    liegt, und prüft die Prüfsumme. Erst danach bekommt die Datei ihren
    Namen: was abbricht oder nicht stimmt, liegt nie als fertig da.
    """
    eintrag = laufzeit(system)
    ziel = ordner or vorrat()
    vorhanden = archiv(system, ziel)
    if vorhanden is not None:
        return vorhanden
    ziel.mkdir(parents=True, exist_ok=True)
    offen, name = tempfile.mkstemp(prefix="laden-", dir=ziel)
    os.close(offen)
    zwischen = Path(name)
    try:
        with urllib.request.urlopen(eintrag.adresse, timeout=LADEN_S) as antwort, \
                open(zwischen, "wb") as datei:
            for stueck in iter(lambda: antwort.read(1 << 20), b""):
                datei.write(stueck)
        gefunden = pruefsumme(zwischen)
        if gefunden != eintrag.sha256:
            raise LaufzeitFehler(f"{eintrag.datei} hat die Prüfsumme {gefunden}, erlaubt ist "
                                 f"{eintrag.sha256}: nicht benutzt.")
        zwischen.replace(ziel / eintrag.datei)
    except OSError as fehler:
        raise LaufzeitFehler(f"{eintrag.adresse} liess sich nicht laden: {fehler}") from None
    finally:
        zwischen.unlink(missing_ok=True)
    return ziel / eintrag.datei


def auspacken(archiv_pfad: Path, ziel: Path) -> Path:
    """
    Packt das Archiv nach ``ziel`` aus und gibt den Ordner ``python`` darin
    zurück. Mit dem Filter «data» von :mod:`tarfile`: kein Pfad aus dem
    Archiv kommt ausserhalb von ``ziel`` an, keine Gerätedatei, keine
    Verknüpfung nach draussen.
    """
    ziel.mkdir(parents=True, exist_ok=True)
    try:
        with tarfile.open(archiv_pfad, "r:gz") as tar:
            tar.extractall(ziel, filter="data")
    except tarfile.TarError as fehler:
        raise LaufzeitFehler(f"{archiv_pfad.name} lässt sich nicht auspacken: {fehler}") from None
    python = ziel / "python"
    if not (python / "bin" / "python3").is_file():
        raise LaufzeitFehler(f"In {archiv_pfad.name} liegt kein python/bin/python3.")
    return python


def main(argumente: Optional[List[str]] = None) -> int:
    leser = argparse.ArgumentParser(description="Das Python, das mit der App kommt.")
    leser.add_argument("was", choices=("holen", "pfad"))
    leser.add_argument("--system", default="linux-x86_64", choices=sorted(LAUFZEITEN))
    gelesen = leser.parse_args(argumente)
    try:
        if gelesen.was == "holen":
            pfad = holen(gelesen.system)
            print(f"{pfad}: Python {laufzeit(gelesen.system).python}, Prüfsumme stimmt.")
        else:
            pfad = archiv(gelesen.system)
            if pfad is None:
                raise LaufzeitFehler(f"Noch nicht geladen: 'python3 werkzeug/laufzeit.py holen "
                                     f"--system {gelesen.system}'.")
            print(pfad)
    except LaufzeitFehler as fehler:
        print(f"Laufzeit: {fehler}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
