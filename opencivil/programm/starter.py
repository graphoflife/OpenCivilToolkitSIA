"""
opencivil/programm/starter.py -- das Programm starten.

VERANTWORTUNG:
``python3 -m opencivil.programm`` startet den Server der Oberflaeche
(:mod:`opencivil.web.server`) mit den Wegen des Programms
(:class:`Programm`), oeffnet ein Fenster (:mod:`opencivil.programm.fenster`)
und endet, wenn keines mehr offen ist
(:mod:`opencivil.programm.anwesenheit`). Den Arbeitsstand legt die Seite
ueber ihn auf die Platte (:mod:`opencivil.programm.arbeitsstand`), in den
Ordner des Benutzers fuer seine Dokumente (:func:`pfade.dokumente`), nicht
ins Programm. Aus seinem Paket
traegt es sich auf Wunsch ins Menue und in Claude Desktop ein
(:mod:`opencivil.programm.einrichtung`) und holt neue Fassungen
(:mod:`opencivil.programm.aktualisieren`).

AUS DEM MENUE:
startet es ohne Terminal; was es meldet, ginge verloren. Mit
``--protokoll`` kommt es in eine Datei im Zustandsordner
(:func:`protokollieren`) -- so startet es der Eintrag im Menue.

EINMAL JE BENUTZER:
Laeuft das Programm schon, startet ein zweiter Aufruf keinen zweiten Server:
er bittet den laufenden um ein neues Fenster (:func:`anklopfen`). Wer laeuft,
haelt eine Sperre auf eine Datei im Zustandsordner
(:func:`~opencivil.programm.sperre.sperren`) und schreibt seine Adresse
daneben.

EINE NEUE FASSUNG:
Eine geholte Fassung laeuft ab dem naechsten Start. Wer das letzte Fenster
schliesst und das Programm gleich wieder oeffnet, traefe aber noch das alte,
das ein paar Sekunden nachlaeuft. Darum nennt ein zweiter Start beim
Anklopfen seinen Code (:data:`~opencivil.programm.paketordner.CODE`): ist
es ein anderer und kein Fenster mehr offen, endet das laufende Programm
sofort, und der zweite Start uebernimmt.

PORT:
:data:`PORT`, immer derselbe: was die Seite sich merkt, legt der Browser je
Adresse ab, und unter einer anderen faende sie es nicht wieder. Ist er
besetzt, nimmt der Server den naechsten freien
(:func:`opencivil.web.server.binden`).
"""

from __future__ import annotations

import argparse
import json
import os
import re
import signal
import sys
import threading
import time
import urllib.request
from pathlib import Path
from typing import Any, Optional, Sequence

from opencivil.core.sprache import SPRACHEN
from opencivil.programm import NAME, einstellungen, fenster, merken, pfade, windows
from opencivil.programm.aktualisieren import Aktualisierung
from opencivil.programm.anwesenheit import Anwesenheit, seite_von
from opencivil.programm.arbeitsstand import DATEINAME, Arbeitsstand
from opencivil.programm.einrichtung import Einrichtung
from opencivil.programm.paketordner import CODE, PYODIDE, PYODIDE_ADRESSE, START, paket
from opencivil.programm.sperre import sperren
from opencivil.web.dienst import Antwort
from opencivil.web.server import binden
from opencivil.web.umschlag import fehlerdaten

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

#: Wohin es mit ``--protokoll`` meldet, auch daneben -- und ab welcher Groesse
#: das Protokoll beim naechsten Start leer beginnt.
PROTOKOLL = "protokoll.txt"
PROTOKOLL_BYTES = 1_000_000

#: Was in :data:`ADRESSE` als Adresse taugt: nur eine auf diesem Rechner.
EIGENE_ADRESSE = re.compile(r"http://127\.0\.0\.1:\d+/")

#: Ohne Proxy: eine Anfrage an 127.0.0.1 geht nie ueber einen.
_DIREKT = urllib.request.build_opener(urllib.request.ProxyHandler({}))


class Programm:
    """
    Das laufende Programm: der Server mit seinen Wegen, wer gerade
    hinschaut, und was es in ``dokumente`` ablegt -- ohne einen eigenen
    Ordner im Ordner des Benutzers fuer seine Dokumente. Was es im Menue und
    in Claude einrichtet, sagt ``einrichtung``, wie es neue Fassungen holt,
    ``aktualisierung``; fehlen sie, nimmt es die seines Pakets
    (:func:`~opencivil.programm.paketordner.paket`) -- aus dem Quellcode
    richtet es nichts ein und holt nichts. Pyodide liegt im Paket neben den
    Fassungen des Programms, nicht in ihnen: der Server liefert es von dort.
    Die Sprache, die die Seite wählt, merkt es sich in ``einstellungsdatei``
    -- dort liest sie der Zugang für Claude (:mod:`opencivil.mcp.server`).
    """

    def __init__(self, port: int, anwesenheit: Optional[Anwesenheit] = None,
                 dokumente: Optional[Path] = None,
                 einrichtung: Optional[Einrichtung] = None,
                 aktualisierung: Optional[Aktualisierung] = None,
                 einstellungsdatei: Optional[Path] = None) -> None:
        self.anwesenheit = anwesenheit or Anwesenheit()
        self.dokumente = dokumente or pfade.dokumente()
        self.einstellungsdatei = einstellungsdatei or pfade.einstellungen() / pfade.EINSTELLUNGEN
        self.arbeitsstand = Arbeitsstand(self.dokumente / DATEINAME)
        ordner = paket()
        if ordner is not None:
            einrichtung = einrichtung or Einrichtung.fuer(ordner)
            aktualisierung = aktualisierung or Aktualisierung.fuer(ordner)
        self.einrichtung = einrichtung
        self.aktualisierung = aktualisierung
        wege = {
            ("GET", "/programm/"): self.steckbrief,
            ("POST", "/programm/hier"): self.hier,
            ("POST", "/programm/weg"): self.weg,
            ("POST", "/programm/fenster"): self.neues_fenster,
            ("GET", "/programm/arbeitsstand"): self.arbeitsstand.lesen,
            ("POST", "/programm/arbeitsstand"): self.arbeitsstand.ablegen,
            ("POST", "/programm/sprache"): self.sprache_merken,
        }
        for art, teil in ((Einrichtung, einrichtung), (Aktualisierung, aktualisierung)):
            wege.update(einstellungen.wege(art, teil))
        self.server = binden(port, wege=wege, ordner={PYODIDE_ADRESSE: ordner / PYODIDE}
                             if ordner is not None else None)
        self.adresse = f"http://127.0.0.1:{self.server.server_address[1]}/"

    # -- Wege ---------------------------------------------------------------

    def steckbrief(self, _rumpf: Any = None) -> Antwort:
        """Wer hier laeuft, und wo sein Arbeitsstand liegt -- fuer die Seite und einen zweiten Start."""
        return Antwort({"programm": NAME, "arbeitsstand": str(self.arbeitsstand.pfad)})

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

    def neues_fenster(self, rumpf: Any = None) -> Antwort:
        """
        Oeffnet ein Fenster -- beim Start, und fuer jeden weiteren. Klopft ein
        Programm mit anderem Code an (``{"code": …}``, Dateikopf, «Eine neue
        Fassung») und ist kein Fenster mehr offen, endet dieses statt dessen.
        """
        code = rumpf.get("code") if isinstance(rumpf, dict) else None
        if isinstance(code, str) and code != str(CODE) and self.anwesenheit.abtreten():
            return _endet()
        if not self.anwesenheit.erwarten():
            return _endet()
        fenster.oeffnen(self.adresse + "web/")
        return self.steckbrief()

    def sprache_merken(self, rumpf: Any) -> Antwort:
        """
        Die Seite hat eine Sprache gewählt (``{"sprache": "fr"}``): ab jetzt
        antwortet auch Claude in ihr. Was sonst in den Einstellungen steht, bleibt.
        """
        sprache = rumpf.get("sprache") if isinstance(rumpf, dict) else None
        if not isinstance(sprache, str) or sprache not in SPRACHEN:
            return Antwort(fehlerdaten(f"Die Sprache «{sprache}» kennt das Werkzeug nicht."), 400)
        merken.ergaenzen(self.einstellungsdatei, sprache=sprache)
        return Antwort({"sprache": sprache})

    # -- Betrieb ------------------------------------------------------------

    def betreiben(self, ordner: Path, *, mit_fenster: bool = True) -> None:
        """Bedient die Oberflaeche, bis kein Fenster mehr offen ist -- oder Strg+C."""
        hinweis = ordner / ADRESSE
        # Bevor eine Seite fragt, was eingerichtet ist.
        nachgezogen = self.einrichtung.nachziehen() if self.einrichtung else []
        with self.server:
            # Vor der ersten Antwort: wer das Programm erreicht hat, findet es auch.
            hinweis.write_text(json.dumps({"adresse": self.adresse, "prozess": os.getpid()}),
                               encoding="utf-8")
            # Erst mit diesem Faden beginnt, was ``finally`` aufraeumt: ``shutdown``
            # wartet auf ihn und kaeme ohne ihn nie zurueck.
            threading.Thread(target=self.server.serve_forever, daemon=True).start()
            try:
                print(f"{NAME} – Oberfläche läuft auf {self.adresse}", flush=True)
                for satz in nachgezogen:
                    print(satz, flush=True)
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


def anklopfen(ordner: Path, *, mit_fenster: bool = True) -> Optional[str]:
    """
    Die Adresse des laufenden Programms, das auf Wunsch ein neues Fenster
    oeffnet -- ``None``, wenn keines antwortet, oder wenn es abtritt, weil
    dieser Start ein anderes Programm ist.
    """
    try:
        adresse = json.loads((ordner / ADRESSE).read_text(encoding="utf-8"))["adresse"]
    except (OSError, ValueError, KeyError, TypeError):
        return None
    if not isinstance(adresse, str) or not EIGENE_ADRESSE.fullmatch(adresse):
        return None
    rumpf = json.dumps({"code": str(CODE)}).encode("utf-8")
    anfrage = (urllib.request.Request(adresse + "programm/fenster", data=rumpf, method="POST")
               if mit_fenster else urllib.request.Request(adresse + "programm/"))
    try:
        with _DIREKT.open(anfrage, timeout=2) as antwort:
            daten = json.load(antwort)
    except (OSError, ValueError):
        return None
    return adresse if isinstance(daten, dict) and daten.get("programm") == NAME else None


def protokollieren(pfad: Path) -> None:
    """
    Leitet alles, was das Programm meldet, in die Datei ``pfad`` -- auch was
    Python bei einem Absturz schreibt. Jeder Start haengt an, mit Zeit und
    Prozess; ab :data:`PROTOKOLL_BYTES` beginnt sie leer. Kuerzen, nicht
    loeschen: ein laufendes Programm schreibt sonst in eine Datei, die es
    nicht mehr gibt.
    """
    pfad.parent.mkdir(parents=True, exist_ok=True)
    # Unter Windows binär: sonst machte das System aus jedem Zeilenende, das
    # Python schon als \r\n schreibt, noch einmal eines -- \r\r\n.
    datei = os.open(pfad, os.O_WRONLY | os.O_CREAT | os.O_APPEND | getattr(os, "O_BINARY", 0),
                    0o600)
    if os.fstat(datei).st_size > PROTOKOLL_BYTES:
        os.ftruncate(datei, 0)
    if sys.stdout is None or sys.stderr is None:
        # Ohne Konsole -- unter Windows aus dem Startmenue, mit pythonw --
        # gibt es keine Kanaele, die sich umleiten liessen: Python schreibt
        # gleich in die Datei.
        sys.stdout = sys.stderr = open(datei, "w", encoding="utf-8", errors="replace",
                                       buffering=1)
    else:
        sys.stdout.flush()
        sys.stderr.flush()
        os.dup2(datei, sys.stdout.fileno())
        os.dup2(datei, sys.stderr.fileno())
        os.close(datei)
    print(f"{time.strftime('%Y-%m-%d %H:%M:%S')} – {NAME} startet, Prozess {os.getpid()}",
          flush=True)


def main(argumente: Optional[Sequence[str]] = None) -> None:
    zerleger = argparse.ArgumentParser(
        prog="python3 -m opencivil.programm",
        description="OpenCivilToolkitSIA als Programm, in einem eigenen Fenster.")
    zerleger.add_argument("--port", type=int, default=PORT)
    zerleger.add_argument("--kein-fenster", action="store_true",
                          help="kein Fenster öffnen, nur den Server – etwa für eine Prüfung")
    zerleger.add_argument("--protokoll", action="store_true",
                          help=f"was es meldet, nach {PROTOKOLL} im Zustandsordner statt ins "
                               f"Terminal – für den Start aus dem Menü")
    gewaehlt = zerleger.parse_args(argumente)
    mit_fenster = not gewaehlt.kein_fenster
    # Endet die Sitzung, kommt SIGTERM -- unter Windows, mit einer Konsole,
    # Strg+Pause: aufraeumen wie nach Strg+C.
    for zeichen in (signal.SIGTERM, getattr(signal, "SIGBREAK", None)):
        if zeichen is not None:
            signal.signal(zeichen, signal.default_int_handler)

    ordner = pfade.zustand()
    if gewaehlt.protokoll:
        protokollieren(ordner / PROTOKOLL)
    eigenes = paket()
    if eigenes is not None and windows.hat_herkunft(eigenes / START):
        # Einmal gefragt, ob es laufen darf, ist genug (windows.py, «Die Marke»).
        print(f"{windows.herkunft_entfernen(eigenes)} Dateien des Pakets sind nicht mehr als "
              f"«aus dem Internet» markiert.", flush=True)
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
