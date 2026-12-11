"""
werkzeug/paketprobe.py -- ein Paket auspacken und starten, wie ein Benutzer es täte.

DAS PROGRAMM (:func:`pruefen_programm`):
Das Zip, das ein Update holt, neben seinen Prüfsummen, in einem leeren
Ordner ausgepackt: es sagt, was es braucht, und bringt kein Pyodide mit;
die Oberfläche startet mit ``start_ui.py`` -- die Seite geht auf, jede
Datei, die sie zum Starten braucht, ist da
(:func:`opencivil.web.bruecke.vorrat`), das Beispiel rechnet --; der Zugang
für MCP meldet sich mit Namen und Fassung und rechnet das Beispiel aus
einer Datei. Beides läuft aus dem ausgepackten Ordner, nicht aus dem Repo:
fehlt dem Paket eine Datei, fällt es hier auf und nicht erst bei dem, der
es geladen hat.

DAS GANZE PAKET (:func:`pruefen_paket`):
nur auf seinem System (:func:`systempaket.hier`), in einem leeren
Benutzerordner (:class:`Benutzer`) -- nie in dem, der die Prüfung startet.
Ausgepackt wie mit einem Doppelklick, auf dem Mac mit ``ditto`` wie der
Finder. Dann, in dieser Reihenfolge:

1. Das Python des Pakets läuft, hat die Fassung aus :mod:`laufzeit` und
   was das Programm braucht.
2. Der Starter für den Doppelklick startet das Programm ohne Fenster: die
   Seite geht auf und rechnet, der Arbeitsstand liegt in den Dokumenten
   des Benutzers, es erkennt sein Paket und trägt sich ins Menü und in
   Claude Desktop ein -- in Einstellungen, die die Prüfung erfindet
   (:data:`ERFUNDEN`): es ergänzt sie und legt sie vorher daneben. Was ein
   Browser als «aus dem Internet» markiert hätte -- unter Windows und auf
   dem Mac --, ist danach nicht mehr markiert.
3. Das Programm startet, wie der Eintrag im Menü es startet -- unter
   Windows mit dem Python ohne Konsole --, und schreibt in sein Protokoll.
4. Der Zugang für MCP, wie Claude Desktop ihn startet, rechnet das
   Beispiel; der Starter für MCP meldet sich.

Jeder Start endet, wie ein Benutzer ihn beendet: eine Seite meldet sich an
und wieder ab, und das Programm endet nach seinem Nachlauf von selbst
(:mod:`opencivil.programm.anwesenheit`), mit dem Code 0.

Kein fremdes Paket: ``subprocess``, ``urllib``, ``zipfile`` und ``tarfile``
aus der Standardbibliothek, auf dem Mac dazu ``ditto`` und ``xattr``.
"""

from __future__ import annotations

import json
import os
import platform
import re
import socket
import subprocess
import sys
import tarfile
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Dict, Iterator, List, Optional, Sequence, Tuple, Union

import paketinhalt  # setzt den Pfad zum Repo und zu den Werkzeugen
import systempaket
from paketinhalt import PYODIDE, PaketFehler
from opencivil import fassung
from opencivil.programm import einrichtung, menue, pfade, starter, system, windows
from opencivil.programm.anwesenheit import NACHLAUF_S
from opencivil.programm.arbeitsstand import DATEINAME
from opencivil.programm.paketordner import (
    BRAUCHT, OBEN, PYTHON, PYTHON_OHNE_KONSOLE, START, STARTER, SUMMEN,
)

#: So lange darf ein Start brauchen, so lange eine Anfrage.
START_S = 60.0
ANFRAGE_S = 120.0

#: So lange läuft ein Programm höchstens noch, nachdem sich die letzte Seite
#: abgemeldet hat: sein Nachlauf und Zeit zum Aufräumen.
ENDE_S = NACHLAUF_S + 45.0

#: Wie sich die Seite nennt, die sich bei einer Prüfung an- und abmeldet.
SEITE = "paketprobe"

#: Die Adresse, die ein Start schreibt, sobald er seinen Port hat -- ohne die
#: Wörter davor: deren Umlaute kämen auf einem Rechner mit anderer Kodierung anders an.
LAEUFT = re.compile(r"http://[^\s/]+")

#: Womit macOS markiert, was aus dem Internet kam (werkzeug/starter/OpenCivil.command).
QUARANTAENE = "com.apple.quarantine"

#: Die Einstellungen von Claude Desktop, die eine Prüfung erfindet -- nie
#: die echten: ein anderer Zugang und ein Eintrag, den das Programm nicht
#: kennt. Beide bleiben, wenn es sich einträgt.
ERFUNDEN: Dict[str, Any] = {"erfunden": "von der Paketprobe",
                            "mcpServers": {"anderer": {"command": "anderer-zugang", "args": ["--probe"]}}}

#: Ohne Proxy: eine Anfrage an 127.0.0.1 geht nie über einen.
_DIREKT = urllib.request.build_opener(urllib.request.ProxyHandler({}))


# ===========================================================================
# Das Programm als Zip
# ===========================================================================

def pruefen_programm(zip_pfad: Path) -> List[str]:
    """
    Prüft das Zip neben seinen Prüfsummen und startet es ausgepackt -- gibt
    zurück, was geprüft ist, Satz für Satz; was nicht stimmt, bricht mit
    :class:`PaketFehler` ab.
    """
    zip_pfad = Path(zip_pfad)
    geprueft = [summe_pruefen(zip_pfad)]
    with tempfile.TemporaryDirectory(prefix="opencivil-programm-",
                                     ignore_cleanup_errors=True) as ordner:
        ordner = Path(ordner)
        with zipfile.ZipFile(zip_pfad) as archiv:
            _nur_oben(archiv.namelist(), zip_pfad)
            archiv.extractall(ordner / "aus")
        ausgepackt = ordner / "aus" / OBEN
        geprueft.append(_braucht_pruefen(ausgepackt))
        geprueft += _oberflaeche(ausgepackt)
        geprueft.append(_mcp([sys.executable, "-X", "utf8", "-E", "-s", "-m", "opencivil.mcp"],
                             ausgepackt, _umgebung(), _beispiel(ordner)))
    return geprueft


def summe_pruefen(pfad: Path) -> str:
    """Steht die Prüfsumme von ``pfad`` in :data:`SUMMEN` daneben? Sonst :class:`PaketFehler`."""
    erwartet = f"{paketinhalt.pruefsumme(pfad)}  {pfad.name}"
    liste = pfad.with_name(SUMMEN)
    if not liste.is_file() or erwartet not in liste.read_text(encoding="utf-8").splitlines():
        raise PaketFehler(f"{liste.name} nennt nicht die Prüfsumme von {pfad.name}.")
    return f"Prüfsumme von {pfad.name} stimmt."


def _braucht_pruefen(ausgepackt: Path) -> str:
    """Das ausgepackte Programm sagt, was es braucht -- wie beim Packen -- und bringt kein Pyodide mit."""
    gelesen = json.loads((ausgepackt / BRAUCHT).read_text(encoding="utf-8"))
    if gelesen != paketinhalt.braucht():
        raise PaketFehler(f"{BRAUCHT} sagt {gelesen}, erwartet ist {paketinhalt.braucht()}.")
    if (ausgepackt / PYODIDE).exists():
        raise PaketFehler(f"Im Programm liegt {PYODIDE} – das kommt nur mit dem ganzen Paket.")
    return (f"Das Programm ist Fassung {gelesen['fassung']}, ohne Pyodide, und braucht Python "
            f"{gelesen['python']}.")


def _oberflaeche(programm: Path) -> List[str]:
    """
    Startet ``start_ui.py`` im ausgepackten Programm und fragt die Adresse,
    die es nennt. Was nicht antwortet, wie es soll, bricht ab, mit dem, was
    die Oberfläche geschrieben hat.
    """
    protokoll = programm.parent / "oberflaeche.txt"
    befehl = [sys.executable, "-X", "utf8", "-E", "-s", "-u", "start_ui.py", "--kein-browser",
              "--port", str(_freier_port())]
    with _gestartet(befehl, programm, _umgebung(), protokoll) as server:
        basis = _warten(server, protokoll)
        try:
            return [_fragen(basis, ohne=PYODIDE)]
        except (PaketFehler, OSError, ValueError, KeyError, IndexError) as fehler:
            raise PaketFehler(f"Die Oberfläche antwortet nicht wie erwartet: {fehler}\n"
                              f"Sie schrieb:\n{_gelesen(protokoll)}") from None


# ===========================================================================
# Das ganze Paket, auf seinem System
# ===========================================================================

class Benutzer:
    """
    Ein leerer Benutzerordner ``heim`` für eine Prüfung, und die Umgebung,
    die ihn für das System ``welches`` zum Ordner des Benutzers macht: das
    Programm legt dorthin, was es sonst in den echten legte.
    """

    def __init__(self, heim: Path, welches: str) -> None:
        self.heim = heim
        gesetzt = {"HOME": str(heim)}
        if welches == system.LINUX:
            gesetzt.update({variable: str(heim / unter) for variable, unter in (
                ("XDG_CONFIG_HOME", ".config"), ("XDG_STATE_HOME", ".local/state"),
                ("XDG_DATA_HOME", ".local/share"), ("XDG_CACHE_HOME", ".cache"))})
        elif welches == system.WINDOWS:
            gesetzt.update(USERPROFILE=str(heim), APPDATA=str(heim / "AppData" / "Roaming"),
                           LOCALAPPDATA=str(heim / "AppData" / "Local"))
        self.gesetzt = gesetzt
        self.umgebung = {**_umgebung(), **gesetzt}

    @contextmanager
    def gilt(self) -> Iterator[None]:
        """Solange gilt der Ordner auch hier: was :mod:`~opencivil.programm.pfade` sagt, sagt es für ihn."""
        vorher = {variable: os.environ.get(variable) for variable in self.gesetzt}
        os.environ.update(self.gesetzt)
        try:
            yield
        finally:
            for variable, wert in vorher.items():
                if wert is None:
                    os.environ.pop(variable, None)
                else:
                    os.environ[variable] = wert


def pruefen_paket(datei: Path) -> List[str]:
    """
    Prüft das Paket ``datei`` neben seinen Prüfsummen und startet es
    ausgepackt, in einem leeren Benutzerordner (Dateikopf) -- gibt zurück,
    was geprüft ist; was nicht stimmt, bricht mit :class:`PaketFehler` ab.
    """
    datei = Path(datei)
    art = systempaket.nach_datei(datei.name)
    if systempaket.hier() != art:
        raise PaketFehler(f"{datei.name} ist für {art.titel} und startet nur dort – hier ist "
                          f"{platform.system()} auf {platform.machine()}.")
    geprueft = [summe_pruefen(datei)]
    with tempfile.TemporaryDirectory(prefix="opencivil-paket-",
                                     ignore_cleanup_errors=True) as ordner:
        ordner = Path(ordner)
        paket = _auspacken(datei, ordner / "aus")
        (ordner / "heim").mkdir()
        benutzer = Benutzer(ordner / "heim", art.welches)
        geprueft.append(_python_laeuft(paket, art, benutzer))
        geprueft += _doppelklick(paket, art, benutzer)
        geprueft.append(_aus_dem_menue(paket, art, benutzer))
        geprueft += _fuer_claude(paket, art, benutzer)
    return geprueft


def _auspacken(datei: Path, ziel: Path) -> Path:
    """
    Packt aus wie ein Doppelklick und gibt den Ordner :data:`OBEN` zurück:
    ein tar.gz mit ``tarfile``, ein Zip auf dem Mac mit ``ditto`` wie der
    Finder -- es setzt die Rechte --, sonst mit ``zipfile``.
    """
    ziel.mkdir(parents=True)
    if datei.name.endswith(".tar.gz"):
        with tarfile.open(datei, "r:gz") as tar:
            _nur_oben(tar.getnames(), datei)
            tar.extractall(ziel, filter="data")
    else:
        with zipfile.ZipFile(datei) as archiv:
            _nur_oben(archiv.namelist(), datei)
            if system.welches() == system.MAC:
                _ausfuehren(["ditto", "-x", "-k", str(datei), str(ziel)])
            else:
                archiv.extractall(ziel)
    return ziel / OBEN


def _python_laeuft(paket: Path, art: systempaket.System, benutzer: Benutzer) -> str:
    """Das Python des Pakets läuft, hat die Fassung aus :mod:`laufzeit` und was das Programm braucht."""
    erwartet = art.laufzeit.python
    gelesen = _ausfuehren([str(paket.joinpath(*PYTHON[art.welches].split("/"))), "-I", "-c",
                           "import ctypes, hashlib, ssl, sys, zlib; print(sys.version.split()[0])"],
                          umgebung=benutzer.umgebung)
    if gelesen.strip() != erwartet:
        raise PaketFehler(f"Das Python im Paket ist nicht {erwartet}: {gelesen.strip()}")
    return f"Das Python im Paket läuft: {erwartet}, mit ssl und ctypes."


def _doppelklick(paket: Path, art: systempaket.System, benutzer: Benutzer) -> List[str]:
    """
    Startet das Programm mit dem Starter für den Doppelklick, ohne Fenster
    (Dateikopf, 2.). Danach liegt im Ordner des Benutzers ``Beispiel.json``,
    die Mappe, mit der die Seite beginnt -- für den Zugang für MCP.
    """
    markiert = _herkunft_markieren(paket, art.welches)
    claude, vorher = _claude_erfinden(art, benutzer)
    protokoll = benutzer.heim / "doppelklick.txt"
    befehl = [str(paket / systempaket.DOPPELKLICK[art.welches]), "--kein-fenster",
              "--port", str(_freier_port())]
    with _gestartet(befehl, benutzer.heim, benutzer.umgebung, protokoll) as prozess:
        basis = _warten(prozess, protokoll)
        try:
            gefragt = _fragen(basis)
            mappe = json.loads(_holen(urllib.parse.urljoin(basis, "api/beispiel")))["mappe"]
            steckbrief = json.loads(_holen(urllib.parse.urljoin(basis, "programm/")))
            for tat in (einrichtung.Einrichtung.ins_menue, einrichtung.Einrichtung.in_claude):
                stand = json.loads(_holen(urllib.parse.urljoin(
                    basis, f"programm/einrichtung/{tat.__name__}"), {"an": True}))
                eintrag = next((e for e in stand["eintraege"] if e["tat"] == tat.__name__), {})
                if not eintrag.get("an"):
                    raise PaketFehler(f"Der Eintrag «{tat.__name__}» ist nicht an: {eintrag}")
        except (PaketFehler, OSError, ValueError, KeyError, IndexError, TypeError) as fehler:
            raise PaketFehler(f"Das Programm antwortet nicht wie erwartet: {fehler}\n"
                              f"Es schrieb:\n{_gelesen(protokoll)}") from None
        _claude_ergaenzt(claude, vorher)
        with benutzer.gilt():
            arbeitsstand = pfade.dokumente() / DATEINAME
            eintrag_im_menue = menue.fuer(art.welches)
        if steckbrief.get("arbeitsstand") != str(arbeitsstand):
            raise PaketFehler(f"Der Arbeitsstand läge in {steckbrief.get('arbeitsstand')}, "
                              f"nicht in {arbeitsstand}.")
        if stand.get("paket") != str(paket.resolve()):
            raise PaketFehler(f"Das Programm erkennt sein Paket nicht: es nennt "
                              f"{stand.get('paket')}, nicht {paket.resolve()}.")
        if eintrag_im_menue.ziel() != paket.resolve():
            raise PaketFehler(f"{eintrag_im_menue.titel} steht kein Eintrag für {paket.resolve()}: "
                              f"{eintrag_im_menue.datei}.")
        _beenden(prozess, basis, protokoll)
    (benutzer.heim / "Beispiel.json").write_text(json.dumps(mappe, ensure_ascii=False),
                                                 encoding="utf-8")
    geblieben = [p.name for p in markiert if _markiert(p, art.welches)]
    if geblieben:
        raise PaketFehler(f"{geblieben[0]} ist nach dem Start noch als «aus dem Internet» "
                          f"markiert.\nDas Programm schrieb:\n{_gelesen(protokoll)}")
    return [gefragt.replace("Die Oberfläche startet", "Das Programm startet mit "
                            + systempaket.DOPPELKLICK[art.welches]),
            f"Es legt den Arbeitsstand in die Dokumente des Benutzers, trägt sich "
            f"{eintrag_im_menue.wo} und in Claude Desktop ein – ergänzt, das Alte daneben"
            + (" und nimmt seinem Ordner die Markierung «aus dem Internet»" if markiert else "")
            + "; es endet von selbst, wenn die letzte Seite gegangen ist."]


def _claude_erfinden(art: systempaket.System, benutzer: Benutzer) -> Tuple[Path, bytes]:
    """Legt :data:`ERFUNDEN` hin, wo Claude Desktop im leeren Benutzerordner seine Einstellungen hätte."""
    with benutzer.gilt():
        datei = einrichtung.claude_datei(art.welches)
    vorher = json.dumps(ERFUNDEN, indent=2).encode("utf-8")
    datei.parent.mkdir(parents=True)
    datei.write_bytes(vorher)
    return datei, vorher


def _claude_ergaenzt(datei: Path, vorher: bytes) -> None:
    """
    Das Programm hat sich in die erfundenen Einstellungen eingetragen, ohne
    etwas davon zu verlieren, und sie vorher daneben gelegt.
    """
    try:
        gelesen = json.loads(datei.read_text(encoding="utf-8"))
        zugaenge = gelesen["mcpServers"]
        geblieben = {**gelesen, "mcpServers": {name: zugang for name, zugang in zugaenge.items()
                                               if name != einrichtung.ZUGANG}}
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as fehler:
        raise PaketFehler(f"{datei} lässt sich nach dem Eintragen nicht lesen: {fehler}") from None
    if einrichtung.ZUGANG not in zugaenge:
        raise PaketFehler(f"In {datei} fehlt der Zugang «{einrichtung.ZUGANG}».")
    if geblieben != ERFUNDEN:
        raise PaketFehler(f"Das Programm hat in {datei} mehr geändert als seinen Zugang: {gelesen}")
    if not any(p != datei and p.read_bytes() == vorher for p in datei.parent.iterdir() if p.is_file()):
        raise PaketFehler(f"Neben {datei} liegen die Einstellungen von vorher nicht.")


def _aus_dem_menue(paket: Path, art: systempaket.System, benutzer: Benutzer) -> str:
    """
    Startet das Programm, wie sein Eintrag im Menü es startet, ohne Fenster
    -- unter Windows mit dem Python ohne Konsole, ohne Kanäle für die
    Ausgabe: es schreibt in sein Protokoll, wie aus dem Startmenü.
    """
    with benutzer.gilt():
        eintrag = menue.fuer(art.welches)
        protokoll = pfade.zustand() / starter.PROTOKOLL
    zusatz = ["--kein-fenster", "--port", str(_freier_port())]
    befehl: Union[str, List[str]]
    if art.welches == system.WINDOWS:
        gelesen = windows.verknuepfung_lesen(eintrag.datei)
        if gelesen is None:
            raise PaketFehler(f"Die Verknüpfung {eintrag.datei} lässt sich nicht lesen.")
        ziel, argumente = gelesen
        if Path(ziel) != paket.resolve().joinpath(*PYTHON_OHNE_KONSOLE.split("/")):
            raise PaketFehler(f"Die Verknüpfung im Startmenü startet {ziel}.")
        befehl = " ".join([subprocess.list2cmdline([ziel]), argumente,
                           subprocess.list2cmdline(zusatz)])
        ausgabe = None
    else:
        befehl = [str(eintrag.ziel() / STARTER), "--protokoll", *zusatz]
        # Was vor dem Protokoll kommt -- ein Fehler beim Start --, steht hier.
        ausgabe = benutzer.heim / "menue.txt"
    with _gestartet(befehl, benutzer.heim, benutzer.umgebung, ausgabe) as prozess:
        try:
            basis = _warten(prozess, protokoll)
            _beenden(prozess, basis, protokoll)
        except PaketFehler as fehler:
            davor = _gelesen(ausgabe) if ausgabe else ""
            raise PaketFehler(f"Aus dem Menü gestartet: {fehler}"
                              + (f"\nVor dem Protokoll:\n{davor}" if davor else "")) from None
    return (f"Wie aus dem Eintrag {eintrag.wo} gestartet"
            + (", mit dem Python ohne Konsole," if art.welches == system.WINDOWS else "")
            + " schreibt es in sein Protokoll und endet von selbst.")


def _fuer_claude(paket: Path, art: systempaket.System, benutzer: Benutzer) -> List[str]:
    """Der Zugang für MCP, wie Claude Desktop ihn startet, und der Starter für MCP."""
    with benutzer.gilt():
        datei = einrichtung.claude_datei(art.welches)
    try:
        zugang = json.loads(datei.read_text(encoding="utf-8"))["mcpServers"][einrichtung.ZUGANG]
        befehl = [zugang["command"], *zugang.get("args", [])]
    except (OSError, ValueError, KeyError, TypeError) as fehler:
        raise PaketFehler(f"In {datei} steht kein Zugang «{einrichtung.ZUGANG}»: {fehler}") from None
    return [
        _mcp(befehl, benutzer.heim, benutzer.umgebung, benutzer.heim / "Beispiel.json",
             wer="Wie Claude Desktop ihn startet, meldet sich der Zugang für MCP"),
        _mcp([str(paket / systempaket.MCP[art.welches])], benutzer.heim, benutzer.umgebung,
             wer=f"Mit {systempaket.MCP[art.welches]} meldet er sich"),
    ]


def _herkunft_markieren(paket: Path, welches: str) -> List[Path]:
    """
    Markiert, was ein Browser markiert hätte, wo das System es tut: unter
    Windows die Herkunft am Starter des Programms und am Python ohne
    Konsole, auf dem Mac die Quarantäne an ``start.py``. Gibt die
    markierten Dateien zurück.
    """
    if welches == system.WINDOWS:
        dateien = [paket / START, paket.joinpath(*PYTHON_OHNE_KONSOLE.split("/"))]
        for datei in dateien:
            with open(f"{datei}{windows.HERKUNFT}", "w", encoding="ascii") as strom:
                strom.write("[ZoneTransfer]\r\nZoneId=3\r\n")
        return dateien
    if welches == system.MAC:
        _ausfuehren(["xattr", "-w", QUARANTAENE, "0081;00000000;Probe;", str(paket / START)])
        return [paket / START]
    return []


def _markiert(datei: Path, welches: str) -> bool:
    if welches == system.WINDOWS:
        return windows.hat_herkunft(datei)
    return subprocess.run(["xattr", "-p", QUARANTAENE, str(datei)],
                          capture_output=True).returncode == 0


# ===========================================================================
# Starten, fragen, beenden
# ===========================================================================

def _umgebung() -> Dict[str, str]:
    """Ohne PYTHONPATH und Ähnliches: das ausgepackte Programm soll nur sich selbst finden."""
    return {k: v for k, v in os.environ.items() if not k.startswith("PYTHON")}


def _freier_port() -> int:
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        return probe.getsockname()[1]


@contextmanager
def _gestartet(befehl: Union[str, Sequence[str]], ordner: Path, umgebung: Dict[str, str],
               ausgabe: Optional[Path]) -> Iterator[subprocess.Popen]:
    """
    Startet ``befehl`` in ``ordner``, was er schreibt, nach ``ausgabe`` --
    ohne ``ausgabe`` ohne Kanäle, wie aus dem Startmenü. Läuft er am Ende
    noch, endet er hart, unter Windows mit allem, was er gestartet hat.
    """
    if ausgabe is None:
        prozess = subprocess.Popen(befehl, cwd=ordner, env=umgebung)
    else:
        with open(ausgabe, "wb") as datei:
            prozess = subprocess.Popen(befehl, cwd=ordner, env=umgebung, stdin=subprocess.DEVNULL,
                                       stdout=datei, stderr=subprocess.STDOUT)
    try:
        yield prozess
    finally:
        if prozess.poll() is None:
            if os.name == "nt":
                subprocess.run(["taskkill", "/T", "/F", "/PID", str(prozess.pid)],
                               capture_output=True)
            prozess.kill()
            prozess.wait()


def _warten(prozess: subprocess.Popen, protokoll: Path) -> str:
    """
    Wartet, bis der Start in ``protokoll`` schreibt, wo er läuft, und gibt
    die Adresse mit «/» am Ende zurück. Gefragt wird so nur er: lauscht am
    Port schon ein anderer Server, startet er nicht, und das fällt hier auf.
    """
    ende = time.monotonic() + START_S
    while True:
        treffer = LAEUFT.search(_gelesen(protokoll))
        if treffer:
            return f"{treffer.group()}/"
        if prozess.poll() is not None or time.monotonic() > ende:
            raise PaketFehler(f"Das Programm startet nicht (Code {prozess.poll()}):\n"
                              f"{_gelesen(protokoll)}")
        time.sleep(0.2)


def _beenden(prozess: subprocess.Popen, basis: str, protokoll: Path) -> None:
    """
    Wie ein Benutzer das letzte Fenster schliesst: eine Seite meldet sich an
    und wieder ab. Das Programm endet danach von selbst, mit dem Code 0.
    """
    for weg in ("programm/hier", "programm/weg"):
        _holen(urllib.parse.urljoin(basis, weg), {"seite": SEITE})
    try:
        code = prozess.wait(timeout=ENDE_S)
    except subprocess.TimeoutExpired:
        raise PaketFehler(f"Das Programm endet nicht von selbst, {ENDE_S:.0f} s nachdem die "
                          f"letzte Seite gegangen ist:\n{_gelesen(protokoll)}") from None
    if code != 0 or "Kein Fenster mehr offen" not in _gelesen(protokoll):
        raise PaketFehler(f"Das Programm endet nicht sauber (Code {code}):\n{_gelesen(protokoll)}")


def _gelesen(protokoll: Path) -> str:
    """Was der Start bisher geschrieben hat."""
    try:
        return protokoll.read_bytes().decode("utf-8", "replace").strip()
    except OSError:
        return ""


def _fragen(basis: str, ohne: str = "") -> str:
    """
    Die Seite mit ihrer Fassung, jede Datei, die sie zum Starten braucht --
    ausser denen unter ``ohne`` --, das Beispiel gerechnet.
    """
    from opencivil.web import bruecke

    if b"url=web/" not in _holen(basis):
        raise PaketFehler("Die Startseite führt nicht zur Oberfläche weiter.")
    vorlage = f'<template id="fassung" data-fassung="{fassung.FASSUNG}">'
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


def _holen(adresse: str, rumpf: Any = None) -> bytes:
    """GET, mit Rumpf POST als JSON; was nicht 200 ist, bricht ab und nennt die Adresse."""
    anfrage = urllib.request.Request(
        adresse, method="GET" if rumpf is None else "POST",
        data=None if rumpf is None else json.dumps(rumpf).encode("utf-8"),
        headers={} if rumpf is None else {"Content-Type": "application/json"})
    try:
        with _DIREKT.open(anfrage, timeout=ANFRAGE_S) as antwort:
            return antwort.read()
    except urllib.error.HTTPError as fehler:
        raise PaketFehler(f"{adresse}: {fehler} – "
                          f"{fehler.read().decode('utf-8', 'replace').strip()[:500]}") from None
    except OSError as fehler:
        raise PaketFehler(f"{adresse}: {fehler}") from None


def _beispiel(ordner: Path) -> Path:
    """Die Mappe, mit der die Seite beginnt, als Datei in ``ordner`` -- für den Zugang für MCP."""
    from opencivil.web import dienst

    datei = ordner / "Beispiel.json"
    datei.write_text(json.dumps(dienst.beispiel({})["mappe"], ensure_ascii=False), encoding="utf-8")
    return datei


def _mcp(befehl: List[str], ordner: Path, umgebung: Dict[str, str],
         beispiel: Optional[Path] = None, wer: str = "Der Zugang für MCP meldet sich") -> str:
    """
    Der Zugang für MCP, gestartet mit ``befehl`` in ``ordner``: ``initialize``
    und die Werkzeuge -- mit ``beispiel`` öffnet er die Datei und rechnet sie.
    """
    nachrichten = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize",
         "params": {"protocolVersion": "2025-06-18", "capabilities": {},
                    "clientInfo": {"name": "paket", "version": "0"}}},
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
    ]
    if beispiel is not None:
        nachrichten += [
            {"jsonrpc": "2.0", "id": 3, "method": "tools/call",
             "params": {"name": "datei_oeffnen", "arguments": {"pfad": str(beispiel)}}},
            {"jsonrpc": "2.0", "id": 4, "method": "tools/call",
             "params": {"name": "rechnen", "arguments": {}}},
        ]
    try:
        lauf = subprocess.run(befehl, cwd=ordner, env=umgebung,
                              input="".join(json.dumps(n) + "\n" for n in nachrichten),
                              capture_output=True, text=True, encoding="utf-8", timeout=ANFRAGE_S)
    except subprocess.TimeoutExpired:
        raise PaketFehler(f"Der Zugang für MCP antwortet nicht in {ANFRAGE_S:.0f} s.") from None
    except OSError as fehler:
        raise PaketFehler(f"Der Zugang für MCP startet nicht: {fehler}") from None
    try:
        antworten = {a["id"]: a for a in map(json.loads, lauf.stdout.splitlines())}
        info = antworten[1]["result"]["serverInfo"]
        werkzeuge = antworten[2]["result"]["tools"]
        gerechnet = [antworten[n]["result"] for n in (3, 4)] if beispiel is not None else []
    except (KeyError, ValueError) as fehler:
        raise PaketFehler(f"Der Zugang für MCP antwortet nicht wie erwartet ({fehler}):\n"
                          f"{lauf.stdout.strip()}\n{lauf.stderr.strip()}") from None
    if info.get("version") != fassung.FASSUNG:
        raise PaketFehler(f"Der Zugang für MCP nennt die Fassung «{info.get('version')}».")
    if not werkzeuge:
        raise PaketFehler("Der Zugang für MCP nennt keine Werkzeuge.")
    for ergebnis in gerechnet:
        if ergebnis.get("isError"):
            raise PaketFehler(f"Der Zugang für MCP rechnet das Beispiel nicht:\n"
                              f"{ergebnis['content'][0]['text']}")
    if gerechnet and "Nachweis" not in gerechnet[-1]["content"][0]["text"]:
        raise PaketFehler(f"Der Zugang für MCP rechnet das Beispiel, nennt aber keinen Nachweis:\n"
                          f"{gerechnet[-1]['content'][0]['text']}")
    return (f"{wer} als «{info['name']}», Fassung {info['version']}, mit {len(werkzeuge)} "
            f"Werkzeugen" + (" – und rechnet das Beispiel aus einer Datei." if gerechnet else "."))


def _nur_oben(namen: Sequence[str], datei: Path) -> None:
    """Alles im Archiv liegt in :data:`OBEN` -- sonst landete es neben dem Ordner."""
    fremd = [n for n in namen if n.rstrip("/") != OBEN and not n.startswith(f"{OBEN}/")]
    if fremd:
        raise PaketFehler(f"In {datei.name} liegt etwas ausserhalb von «{OBEN}/»: {fremd[0]}.")


def _ausfuehren(befehl: List[str], umgebung: Optional[Dict[str, str]] = None) -> str:
    """Führt ``befehl`` aus und gibt zurück, was er schreibt; was scheitert, bricht ab."""
    try:
        lauf = subprocess.run(befehl, env=umgebung, capture_output=True, text=True,
                              encoding="utf-8", errors="replace", timeout=ANFRAGE_S)
    except (OSError, subprocess.TimeoutExpired) as fehler:
        raise PaketFehler(f"{befehl[0]} läuft nicht: {fehler}") from None
    if lauf.returncode != 0:
        raise PaketFehler(f"{' '.join(befehl[:3])} … scheitert (Code {lauf.returncode}):\n"
                          f"{(lauf.stdout + lauf.stderr).strip()}")
    return lauf.stdout
