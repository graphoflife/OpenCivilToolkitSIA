"""
opencivil/programm/starter.py -- das Programm starten.

VERANTWORTUNG:
``python3 -m opencivil.programm`` startet den Server der Oberflaeche
(:mod:`opencivil.web.server`) mit den Wegen des Programms
(:class:`Programm`), oeffnet ein Fenster (:mod:`opencivil.programm.fenster`)
und endet, wenn keines mehr offen ist
(:mod:`opencivil.programm.anwesenheit`). Den Arbeitsstand legt die Seite
ueber ihn auf die Platte (:mod:`opencivil.programm.arbeitsstand`), in den
Ordner des Benutzers fuer seine Dokumente (:func:`pfade.dokumente`) --
dorthin auch einen Bericht mit PDF, nicht ins Programm.

EINMAL JE BENUTZER:
Laeuft das Programm schon, startet ein zweiter Aufruf keinen zweiten Server:
er bittet den laufenden um ein neues Fenster (:func:`anklopfen`). Wer laeuft,
haelt eine Sperre auf eine Datei im Zustandsordner (:func:`sperren`) und
schreibt seine Adresse daneben. Die Sperre loest das System, wenn der Prozess
endet -- auch nach einem Absturz bleibt keine stehen.

PORT:
:data:`PORT`, immer derselbe: was die Seite sich merkt, legt der Browser je
Adresse ab, und unter einer anderen faende sie es nicht wieder. Ist er
besetzt, nimmt der Server den naechsten freien
(:func:`opencivil.web.server.binden`).
"""

from __future__ import annotations

import argparse
import fcntl
import json
import os
import re
import signal
import threading
import time
import urllib.request
from pathlib import Path
from typing import Any, BinaryIO, Optional, Sequence

from opencivil.programm import fenster, pfade
from opencivil.programm.anwesenheit import Anwesenheit, seite_von
from opencivil.programm.arbeitsstand import DATEINAME, Arbeitsstand
from opencivil.web.dienst import Antwort
from opencivil.web.server import bericht_mit_pdf, binden
from opencivil.web.umschlag import fehlerdaten

#: Der Ordner fuer Berichte mit PDF, in den Dokumenten des Benutzers.
BERICHTE = "Berichte"

#: Wie das Programm sich nennt, wenn ein zweiter Start fragt, wer da laeuft.
NAME = "OpenCivilToolkitSIA"

#: Der Port des Programms -- 262 wie die SIA 262.
PORT = 8262

#: So lange klopft ein zweiter Start beim laufenden Programm an, das vielleicht
#: eben erst startet oder gerade endet, in Sekunden.
ANKLOPFEN_S = 15.0

#: Wie oft das Programm nachsieht, ob noch ein Fenster offen ist.
TAKT_S = 1.0

#: Die Datei im Zustandsordner, auf die das laufende Programm seine Sperre haelt.
SPERRE = "laeuft.lock"

#: Die Datei daneben, in der steht, wo es laeuft.
ADRESSE = "laeuft.json"

#: Was in :data:`ADRESSE` als Adresse taugt: nur eine auf diesem Rechner.
EIGENE_ADRESSE = re.compile(r"http://127\.0\.0\.1:\d+/")

#: Ohne Proxy: eine Anfrage an 127.0.0.1 geht nie ueber einen.
_DIREKT = urllib.request.build_opener(urllib.request.ProxyHandler({}))


class Programm:
    """
    Das laufende Programm: der Server mit seinen Wegen, wer gerade
    hinschaut, und was es in ``dokumente`` ablegt -- ohne einen eigenen
    Ordner im Ordner des Benutzers fuer seine Dokumente.
    """

    def __init__(self, port: int, anwesenheit: Optional[Anwesenheit] = None,
                 dokumente: Optional[Path] = None) -> None:
        self.anwesenheit = anwesenheit or Anwesenheit()
        self.dokumente = dokumente or pfade.dokumente()
        self.arbeitsstand = Arbeitsstand(self.dokumente / DATEINAME)
        self.server = binden(port, wege={
            ("GET", "/programm/"): self.steckbrief,
            ("POST", "/programm/hier"): self.hier,
            ("POST", "/programm/weg"): self.weg,
            ("POST", "/programm/fenster"): self.neues_fenster,
            ("GET", "/programm/arbeitsstand"): self.arbeitsstand.lesen,
            ("POST", "/programm/arbeitsstand"): self.arbeitsstand.ablegen,
            ("POST", "/api/bericht"): self.bericht,
        })
        self.adresse = f"http://127.0.0.1:{self.server.server_address[1]}/"

    # -- Wege ---------------------------------------------------------------

    def steckbrief(self, _rumpf: Any = None) -> Antwort:
        """Wer hier laeuft, und wo sein Arbeitsstand liegt -- fuer die Seite und einen zweiten Start."""
        return Antwort({"programm": NAME, "arbeitsstand": str(self.arbeitsstand.pfad)})

    def bericht(self, rumpf: Any) -> Antwort:
        """Ein Bericht mit PDF, in den Dokumenten -- nicht im Ordner des Programms, den ein Update ersetzt."""
        return bericht_mit_pdf(rumpf, self.dokumente / BERICHTE)

    def hier(self, rumpf: Any) -> Antwort:
        """Eine Seite meldet sich: sie ist offen."""
        seite = seite_von(rumpf)
        if seite is None:
            return _ohne_seite()
        return self.steckbrief() if self.anwesenheit.hier(seite) else _endet()

    def weg(self, rumpf: Any) -> Antwort:
        """Eine Seite meldet sich ab."""
        seite = seite_von(rumpf)
        if seite is None:
            return _ohne_seite()
        self.anwesenheit.weg(seite)
        return Antwort({})

    def neues_fenster(self, _rumpf: Any = None) -> Antwort:
        """Oeffnet ein Fenster -- beim Start, und fuer jeden weiteren."""
        if not self.anwesenheit.erwarten():
            return _endet()
        fenster.oeffnen(self.adresse + "web/")
        return self.steckbrief()

    # -- Betrieb ------------------------------------------------------------

    def betreiben(self, ordner: Path, *, mit_fenster: bool = True) -> None:
        """Bedient die Oberflaeche, bis kein Fenster mehr offen ist -- oder Strg+C."""
        hinweis = ordner / ADRESSE
        with self.server:
            # Vor der ersten Antwort: wer das Programm erreicht hat, findet es auch.
            hinweis.write_text(json.dumps({"adresse": self.adresse, "prozess": os.getpid()}),
                               encoding="utf-8")
            # Erst mit diesem Faden beginnt, was ``finally`` aufraeumt: ``shutdown``
            # wartet auf ihn und kaeme ohne ihn nie zurueck.
            threading.Thread(target=self.server.serve_forever, daemon=True).start()
            try:
                print(f"{NAME} – Oberfläche läuft auf {self.adresse}", flush=True)
                if mit_fenster:
                    self.neues_fenster()
                while not self.anwesenheit.verlassen():
                    time.sleep(TAKT_S)
                print("Kein Fenster mehr offen – beendet.", flush=True)
            except KeyboardInterrupt:
                print("\nBeendet.", flush=True)
            finally:
                self.server.shutdown()
                hinweis.unlink(missing_ok=True)


def _ohne_seite() -> Antwort:
    return Antwort(fehlerdaten("Welche Seite? Im Rumpf fehlt «seite»."), 400)


def _endet() -> Antwort:
    return Antwort(fehlerdaten("Das Programm endet gerade – bitte neu starten."), 503)


# ===========================================================================
# Einmal je Benutzer
# ===========================================================================


def sperren(pfad: Path) -> Optional[BinaryIO]:
    """
    Die Sperre des laufenden Programms: die Datei ``pfad``, offen und gesperrt
    -- ``None``, wenn ein anderer Prozess sie haelt. Sie gilt, bis die Datei
    zu ist oder der Prozess endet.
    """
    pfad.parent.mkdir(parents=True, exist_ok=True)
    datei = open(pfad, "ab")
    try:
        fcntl.flock(datei, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        datei.close()
        return None
    return datei


def anklopfen(ordner: Path, *, mit_fenster: bool = True) -> Optional[str]:
    """
    Die Adresse des laufenden Programms, das auf Wunsch ein neues Fenster
    oeffnet -- ``None``, wenn keines antwortet.
    """
    try:
        adresse = json.loads((ordner / ADRESSE).read_text(encoding="utf-8"))["adresse"]
    except (OSError, ValueError, KeyError, TypeError):
        return None
    if not isinstance(adresse, str) or not EIGENE_ADRESSE.fullmatch(adresse):
        return None
    anfrage = (urllib.request.Request(adresse + "programm/fenster", data=b"{}", method="POST")
               if mit_fenster else urllib.request.Request(adresse + "programm/"))
    try:
        with _DIREKT.open(anfrage, timeout=2) as antwort:
            daten = json.load(antwort)
    except (OSError, ValueError):
        return None
    return adresse if isinstance(daten, dict) and daten.get("programm") == NAME else None


def main(argumente: Optional[Sequence[str]] = None) -> None:
    zerleger = argparse.ArgumentParser(
        prog="python3 -m opencivil.programm",
        description="OpenCivilToolkitSIA als Programm, in einem eigenen Fenster.")
    zerleger.add_argument("--port", type=int, default=PORT)
    zerleger.add_argument("--kein-fenster", action="store_true",
                          help="kein Fenster öffnen, nur den Server – etwa für eine Prüfung")
    gewaehlt = zerleger.parse_args(argumente)
    mit_fenster = not gewaehlt.kein_fenster
    # Endet die Sitzung, kommt SIGTERM: aufraeumen wie nach Strg+C.
    signal.signal(signal.SIGTERM, signal.default_int_handler)

    ordner = pfade.zustand()
    frist = time.monotonic() + ANKLOPFEN_S
    while True:
        sperre = sperren(ordner / SPERRE)
        if sperre is not None:
            with sperre:
                Programm(gewaehlt.port).betreiben(ordner, mit_fenster=mit_fenster)
            return
        adresse = anklopfen(ordner, mit_fenster=mit_fenster)
        if adresse is not None:
            print(f"{NAME} läuft schon auf {adresse}")
            return
        if time.monotonic() > frist:
            raise SystemExit(f"{NAME} läuft schon, antwortet aber nicht – das laufende Programm "
                             f"beenden und neu starten. Wo es läuft: {ordner / ADRESSE}")
        time.sleep(0.2)
