"""
opencivil/projekt/datei.py -- eine Projektdatei auf der Platte.

VERANTWORTUNG:
Wie eine Mappe in ihrer Datei steht (:func:`als_text`, so auch jedes andere
Objekt, das das Programm schreibt), wie sie geschrieben
wird, ohne dass ein Abbruch die alte zerstoert (:func:`schreiben`), und dass
eine Datei einer anderen Datenfassung vorher beiseitegelegt wird
(:func:`sichern`, :func:`beiseitelegen`). Fuer den Zugang ueber MCP
(:mod:`opencivil.mcp.sitzung`) und das Programm: seinen Arbeitsstand
(:mod:`opencivil.programm.arbeitsstand`) und was es in fremde Dateien
eintraegt (:mod:`opencivil.programm.einrichtung`).

Was nicht geht, sagt ein :class:`DateiFehler`, in einem Satz fuer den
Benutzer.
"""

from __future__ import annotations

import itertools
import json
import os
import shutil
import stat
from pathlib import Path
from typing import Any, Mapping, Optional

from opencivil.core.sprache import T
from opencivil.projekt.datenfassung import (
    DATENFASSUNG, angegebene_datenfassung, datenfassung_von,
)
from opencivil.projekt.meldung import ProjektFehler


class DateiFehler(Exception):
    """Eine Datei laesst sich nicht schreiben oder nicht sichern -- ein Satz, der so zurueckgeht."""


def als_text(daten: Mapping[str, Any]) -> str:
    """
    Ein Objekt, wie es in seiner Datei steht -- eine Mappe
    (``Mappe.als_dict()``), was sich das Programm merkt
    (:mod:`~opencivil.programm.merken`), die Einstellungen von Claude:
    eingerueckt, damit es sich lesen und in einer Versionsverwaltung
    vergleichen laesst, Umlaute wie sie sind, am Schluss ein Zeilenende.
    """
    return json.dumps(daten, indent=2, ensure_ascii=False) + "\n"


def sichern(ziel: Path, *, alles: bool = False) -> Optional[Path]:
    """
    Legt eine Projektdatei einer aelteren Datenfassung beiseite, bevor sie
    ueberschrieben wird: «Halle.json» bleibt als «Halle (Datenfassung 0).json»
    -- eine aeltere Fassung des Werkzeugs oeffnet sie noch. Steht dort schon
    eine andere Sicherung, bleibt auch sie: die neue heisst dann «Halle
    (Datenfassung 0) 2.json». ``None``, wo nichts zu sichern ist -- keine
    Datei, kein JSON-Objekt, schon die Datenfassung von heute. Eine Datei
    einer neueren Datenfassung -- oder mit einer, die es nicht gibt --
    ueberschreibt diese Fassung nicht, wie sie sie auch nicht oeffnet
    (:func:`~opencivil.projekt.datenfassung.datenfassung_von`).

    Mit ``alles`` weist es nichts ab und laesst nichts weg: jede Datei, die
    nicht in der Datenfassung von heute dasteht, bleibt daneben -- auch eine
    neuere, als «Halle (Datenfassung 2).json», und eine, die keine
    Projektdatei ist, als «Halle (unlesbar).json». Fuer eine Datei, die
    niemand ausdruecklich ueberschreibt: den Arbeitsstand des Programms.
    """
    try:
        inhalt = ziel.read_bytes()
    except OSError:
        return None
    bezeichnung = _bezeichnung(ziel, inhalt, alles)
    return None if bezeichnung is None else beiseitelegen(ziel, inhalt, bezeichnung)


def beiseitelegen(ziel: Path, inhalt: bytes, bezeichnung: str) -> Path:
    """
    Legt ``ziel`` mit seinem ``inhalt`` daneben, als «Halle (bezeichnung).json»;
    steht dort schon eine andere Kopie, als «Halle (bezeichnung) 2.json» und so
    fort. Eine gleiche wird nicht verdoppelt: dann ist sie die Sicherung. Gibt
    die Sicherung zurueck; laesst sie sich nicht anlegen, sagt es ein
    :class:`DateiFehler` -- dann darf auch nichts geschrieben werden.
    """
    for nummer in itertools.count(1):
        sicherung = ziel.with_name(f"{ziel.stem} ({bezeichnung})"
                                   f"{f' {nummer}' if nummer > 1 else ''}{ziel.suffix}")
        if not sicherung.exists():
            break
        if sicherung.read_bytes() == inhalt:
            return sicherung
    try:
        shutil.copy2(ziel, sicherung)
    except OSError as fehler:
        raise DateiFehler(T("Die Sicherung {sicherung} lässt sich nicht anlegen "
                            "({fehler.strerror}) – nichts geschrieben.",
                            sicherung=sicherung, fehler=fehler)) from None
    return sicherung


def _bezeichnung(ziel: Path, inhalt: bytes, alles: bool) -> Optional[str]:
    """Was in der Klammer der Sicherung von ``inhalt`` steht -- ``None``, wo keine noetig ist."""
    try:
        roh = json.loads(inhalt.decode("utf-8"))
    except ValueError:          # auch kein UTF-8
        roh = None
    if not isinstance(roh, dict):
        return "unlesbar" if alles else None
    try:
        fassung = angegebene_datenfassung(roh) if alles else datenfassung_von(roh)
    except ProjektFehler as fehler:
        if alles:
            return "unlesbar"
        raise DateiFehler(T("{ziel}: {fehler} Überschrieben wird sie nicht.",
                            ziel=ziel, fehler=fehler)) from None
    return None if fassung == DATENFASSUNG else f"Datenfassung {fassung}"


def schreiben(ziel: Path, text: str) -> None:
    """
    Schreibt ``text`` nach ``ziel``, als UTF-8: erst ganz daneben, dann an
    seinen Ort. Bricht etwas ab, bleibt die alte Datei heil. Die neue hat die
    Rechte der alten, von Anfang an: was nur ihr Besitzer lesen durfte -- in
    den Einstellungen von Claude etwa ein Schluessel --, liest auch danach
    kein anderer.
    """
    if ziel.is_dir():
        raise DateiFehler(T("{ziel} ist ein Ordner – einen Dateinamen angeben.", ziel=ziel))
    zwischen = ziel.with_name(f".{ziel.name}.entsteht")
    try:
        rechte: Optional[int] = stat.S_IMODE(ziel.stat().st_mode)
    except OSError:
        rechte = None               # eine neue Datei: wie jede, abzueglich der umask
    try:
        ziel.parent.mkdir(parents=True, exist_ok=True)
        # Was ein Abbruch liegen liess, hat vielleicht andere Rechte: weg damit.
        zwischen.unlink(missing_ok=True)
        # Zeilenenden wie geschrieben, auch unter Windows: dieselbe Datei auf
        # jedem System. Dafür binär -- sonst setzte Windows vor jedes \n ein \r.
        neu = os.open(zwischen, os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_BINARY", 0),
                      0o666 if rechte is None else rechte)
        with open(neu, "w", encoding="utf-8", newline="") as datei:
            if rechte is not None:
                # Noch leer: ganz die Rechte der alten, auch wo die umask mehr naehme.
                os.chmod(zwischen, rechte)
            datei.write(text)
        os.replace(zwischen, ziel)
    except OSError as fehler:
        zwischen.unlink(missing_ok=True)
        raise DateiFehler(T("{ziel} lässt sich nicht schreiben: {fehler.strerror}.",
                            ziel=ziel, fehler=fehler)) from None
