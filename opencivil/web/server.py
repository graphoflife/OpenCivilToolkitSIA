"""
opencivil/web/server.py -- Schlanker HTTP-Server fuer die Oberflaeche.

VERANTWORTUNG:
Liefert die Dateien der Oberflaeche aus und reicht Anfragen an
:mod:`opencivil.web.dienst` weiter. Mehr nicht -- gerechnet wird ausschliesslich
dort, und zwar von demselben Code, der im Browser unter Pyodide laeuft.

Bewusst nur mit der Standardbibliothek gebaut. Der Rechenkern kommt ohne
Fremdpakete aus; das soll auch fuer den Server gelten, damit das ganze Werkzeug
mit einem blossen ``python3`` laeuft.

WARUM ES IHN NEBEN DER BROWSERFASSUNG NOCH GIBT:
Zwei Dinge kann nur er. Erstens startet die Oberflaeche sofort, statt erst
einige Sekunden auf Pyodide zu warten. Zweitens kann er den Bericht mit einer
richtigen TeX-Maschine zu PDF uebersetzen -- im Browser bleibt es beim ``.tex``.

WURZEL DES DOKUMENTBAUMS:
Ausgeliefert wird vom Projektverzeichnis aus, nicht von ``web/``. Das ist
Absicht: auf GitHub Pages liegt das Repo genauso im Netz, und die Bruecke im
Browser holt sich die ``.py``-Dateien unter ``/opencivil/…``. Waere die Wurzel
hier eine andere, haetten die Adressen auf beiden Wegen verschiedene Tiefe --
und genau solche Unterschiede faellt einem erst auf der veroeffentlichten Seite
auf die Fuesse.

SICHERHEIT:
Der Server bindet sich nur an 127.0.0.1. Er ist ein Arbeitsgeraet fuer den
eigenen Rechner, nicht fuer ein Netz. Ausgeliefert werden nur die in
:data:`OEFFENTLICH` genannten Ordner, und Pfadausbrueche sind geprueft.

Andere Webseiten im selben Browser kommen nicht an ihn heran
(:func:`abgewiesen`): eine Anfrage unter einem anderen Namen als 127.0.0.1
oder localhost weist er ab -- sonst gaebe sich eine fremde Seite, deren
Name auf 127.0.0.1 zeigt, als diese aus --, und ein POST einer anderen
Seite ebenso: sonst liesse jede Webseite ihn einen Bericht schreiben und
TeX laufen.

PORT:
Ist der gewuenschte Port besetzt, nimmt er den naechsten freien
(:func:`binden`) und sagt, welchen.

WEITERE WEGE:
Was er neben den Dateien und dem Rechendienst beantwortet, bekommt er beim
Start (:attr:`Server.wege`) -- das Programm auf dem eigenen Rechner
(:mod:`opencivil.programm`) haengt so seine an. Der Server selbst weiss
nichts davon. Ebenso, wenn eine Adresse auf einen Ordner ausserhalb der
Wurzel zeigt (:attr:`Server.ordner`): im Paket des Programms liegt Pyodide
neben dem Programm, nicht darin.

AUFRUF::

    python3 start_ui.py
    # oder
    python3 -m opencivil.web.server --port 8080
"""

from __future__ import annotations

import errno
import ipaddress
import json
import mimetypes
import os
import socketserver
import traceback
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, Callable, Dict, Mapping, Optional, Tuple
from urllib.parse import unquote, urlparse

from opencivil.bericht.latex_dokument import finde_tex_maschine, uebersetze
from opencivil.web import dienst
from opencivil.web.umschlag import nach_json

WURZEL = Path(__file__).resolve().parents[2]
AUSGABE_ORDNER = WURZEL / "ausgabe"

#: Was aus dem Projektverzeichnis ins Netz darf. ``opencivil`` muss dabei sein:
#: das Notizbuch verweist je Modul auf seinen Quelltext; ``notizbuch`` zeigt
#: die Oberflaeche unter «Dokumentation».
OEFFENTLICH = ("web", "opencivil", "notizbuch")

#: Einzelne Dateien im Wurzelverzeichnis, die ebenfalls ausgeliefert werden.
OEFFENTLICHE_DATEIEN = ("index.html", "favicon.ico")

#: Unter welchen Namen der Server erreichbar ist, solange er nur auf dem eigenen
#: Rechner hoert.
EIGENE_NAMEN = ("127.0.0.1", "localhost", "::1")

#: Wie viele Ports nach dem gewuenschten er versucht, wenn dieser besetzt ist.
AUSWEICHEN = 20

#: Ein Weg neben dem Rechendienst (:attr:`Server.wege`): bekommt den Rumpf
#: der Anfrage als JSON -- bei GET ``{}`` -- und antwortet wie der Dienst.
Weg = Callable[[Any], dienst.Antwort]

# application/wasm ist nicht bloss Kosmetik: ohne diesen Typ verweigert
# WebAssembly.instantiateStreaming den Dienst und Pyodide faellt auf einen
# langsameren Weg zurueck.
mimetypes.add_type("application/javascript", ".js")
mimetypes.add_type("application/javascript", ".mjs")
mimetypes.add_type("application/wasm", ".wasm")
mimetypes.add_type("font/woff2", ".woff2")
mimetypes.add_type("text/x-python; charset=utf-8", ".py")
mimetypes.add_type("text/markdown; charset=utf-8", ".md")


# ===========================================================================
# Was nur der Server kann: PDF
# ===========================================================================


def bericht_mit_pdf(rumpf: dict, ordner: Optional[Path] = None) -> dienst.Antwort:
    """
    Der Bericht des Dienstes, zusaetzlich auf die Platte gelegt und uebersetzt
    -- in ``ordner``, sonst :data:`AUSGABE_ORDNER`.

    Das ``.tex`` stammt unveraendert aus :func:`opencivil.web.dienst.bericht` --
    hier kommt nur dazu, was ein Browser nicht kann.
    """
    pdf = rumpf.get("pdf", True)
    antwort = dienst.bearbeite("bericht", {k: v for k, v in rumpf.items() if k != "pdf"})
    if antwort.ist_fehler or not pdf:
        return antwort

    pfad = ((ordner or AUSGABE_ORDNER) / antwort.daten["dateiname"]).with_suffix(".tex")
    pfad.parent.mkdir(parents=True, exist_ok=True)
    pfad.write_text(antwort.daten["tex"], encoding="utf-8")

    ergebnis = uebersetze(pfad)
    return dienst.Antwort({
        **antwort.daten,
        "tex_pfad": str(pfad),
        "pdf_pfad": str(ergebnis.pdf_pfad) if ergebnis.hat_pdf else "",
        "maschine": ergebnis.maschine,
        "meldung": ergebnis.meldung,
    })


# ===========================================================================
# Statische Dateien
# ===========================================================================


def aufloesen(pfad: str, ordner: Optional[Mapping[str, Path]] = None) -> Path | None:
    """
    Wandelt eine Adresse in eine Datei -- oder ``None``, wenn sie nicht darf.

    Erlaubt ist nur, was in :data:`OEFFENTLICH` und
    :data:`OEFFENTLICHE_DATEIEN` steht. Alles andere im Projektverzeichnis --
    ``daten/``, ``.git/``, ``tests/`` -- bleibt draussen, auch wenn der Server
    ohnehin nur auf 127.0.0.1 horcht. Beginnt die Adresse mit einem Schluessel
    von ``ordner``, etwa ``web/vendor/pyodide``, liegt die Datei in dessen
    Ordner statt unter der Wurzel -- mit denselben Pruefungen.

    Die Adresse kommt verschluesselt: «Statische Höhe.md» als
    ``Statische%20H%C3%B6he.md``. Erst entschluesselt, dann geprueft -- sonst
    fiele ein ``%2E%2E`` an der Pruefung auf ``..`` vorbei.
    """
    teile = [t for t in unquote(pfad).split("/") if t not in ("", ".")]
    if not teile:
        teile = ["index.html"]
    if ".." in teile:
        return None
    if teile[0] not in OEFFENTLICH and not (
            len(teile) == 1 and teile[0] in OEFFENTLICHE_DATEIEN):
        return None

    basis = WURZEL
    for adresse, woanders in (ordner or {}).items():
        vorne = adresse.split("/")
        if teile[:len(vorne)] == vorne:
            basis, teile = woanders, teile[len(vorne):] or ["index.html"]
            break
    ziel = (basis / Path(*teile)).resolve()
    # Guertel und Hosenträger: auch nach dem Aufloesen von Verknuepfungen muss
    # die Datei noch unterhalb ihrer Wurzel liegen.
    if not ziel.is_relative_to(basis.resolve()):
        return None
    if ziel.is_dir():
        # /web/ meint /web/index.html -- so haelt es auch GitHub Pages.
        ziel = ziel / "index.html"
    return ziel if ziel.is_file() else None


# ===========================================================================
# Wer darf
# ===========================================================================


def abgewiesen(adresse: str, methode: str, kopf: Mapping[str, str]) -> str:
    """
    Warum eine Anfrage abgewiesen wird -- leer, wenn sie darf. ``adresse``
    ist die, an die der Server gebunden ist, ``kopf`` die Kopfzeilen der
    Anfrage.

    Hoert er nur auf dem eigenen Rechner, muss die Anfrage ihn unter einem
    seiner Namen meinen (:data:`EIGENE_NAMEN`). Ein POST muss von seiner
    eigenen Seite kommen: Browser nennen die Herkunft (``Origin``), und die
    muss die Adresse sein, unter der er gefragt wird. Wo sie fehlt, fragt
    kein Browser -- etwa ein Skript auf dem Rechner, das ohnehin alles kann.
    """
    host = kopf.get("Host") or ""
    if _loopback(adresse) and _hostname(host) not in EIGENE_NAMEN:
        return f"Nur unter {EIGENE_NAMEN[0]} oder {EIGENE_NAMEN[1]} erreichbar, nicht unter «{host}»."
    herkunft = kopf.get("Origin")
    if methode == "POST" and herkunft is not None and herkunft != f"http://{host}":
        return f"Anfragen einer anderen Seite ({herkunft}) nimmt der Server nicht an."
    return ""


def _loopback(adresse: str) -> bool:
    try:
        return ipaddress.ip_address(adresse).is_loopback
    except ValueError:
        return adresse == "localhost"


def _hostname(host: str) -> str:
    """«127.0.0.1:8080» -> «127.0.0.1», «[::1]:8080» -> «::1»."""
    if host.startswith("["):
        return host[1:host.find("]")].lower()
    return host.rsplit(":", 1)[0].lower()


# ===========================================================================
# HTTP
# ===========================================================================


class Handler(BaseHTTPRequestHandler):
    server_version = "OpenCivilToolkitSIA"
    protocol_version = "HTTP/1.1"

    # -- Antworten ----------------------------------------------------------

    def _json(self, daten: Any, status: int = 200) -> None:
        rumpf = nach_json(daten).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(rumpf)))
        self.send_header("Cache-Control", "no-store")
        if self.close_connection:
            self.send_header("Connection", "close")
        self.end_headers()
        self.wfile.write(rumpf)

    def _antwort(self, antwort: dienst.Antwort) -> None:
        self._json(antwort.daten, antwort.status)

    def _fehler(self, status: int, meldung: str, spur: str = "") -> None:
        # Ein abgewiesener POST hat seinen Rumpf noch in der Leitung. Bliebe die
        # Verbindung offen, laese der Server ihn als naechste Anfrage, und deren
        # Antwort bekaeme, wer die Verbindung als naechster benutzt.
        self.close_connection = True
        self._json({"fehler": meldung, "spur": spur}, status)

    # -- Verteilung ---------------------------------------------------------

    def _darf(self) -> bool:
        """Weist ab, was nicht darf (:func:`abgewiesen`) -- True, wenn die Anfrage darf."""
        grund = abgewiesen(self.server.server_address[0], self.command, self.headers)
        if grund:
            self._fehler(403, grund)
        return not grund

    def _weg(self, pfad: str) -> Optional[Weg]:
        """
        Wer die Anfrage beantwortet: ein Weg des Servers (:attr:`Server.wege`)
        oder unter ``/api/`` der Rechendienst -- ``None`` fuer alles andere,
        bei GET eine Datei.
        """
        eigener = self.server.wege.get((self.command, pfad))
        if eigener is not None or not pfad.startswith("/api/"):
            return eigener
        name = pfad[len("/api/"):]
        if name == "bericht" and self.command == "POST":
            return bericht_mit_pdf
        # Bei GET ohne Rumpf -- taugt fuer katalog und beispiel.
        return lambda rumpf: dienst.bearbeite(name, rumpf)

    def _beantworten(self, tun: Callable[[], None]) -> None:
        try:
            tun()
        except Exception as exc:  # pragma: no cover -- Notnagel
            self._fehler(500, f"{type(exc).__name__}: {exc}", traceback.format_exc())

    def do_GET(self) -> None:  # noqa: N802
        if not self._darf():
            return
        pfad = urlparse(self.path).path
        weg = self._weg(pfad)
        if weg is None:
            return self._beantworten(lambda: self._statisch(pfad))
        self._beantworten(lambda: self._antwort(weg({})))

    def do_POST(self) -> None:  # noqa: N802
        if not self._darf():
            return
        pfad = urlparse(self.path).path
        weg = self._weg(pfad)
        if weg is None:
            return self._fehler(404, f"Unbekannter Endpunkt: POST {pfad}")
        try:
            laenge = int(self.headers.get("Content-Length") or 0)
            roh = self.rfile.read(laenge) if laenge else b"{}"
            rumpf = json.loads(roh.decode("utf-8") or "{}")
        except (ValueError, UnicodeDecodeError) as exc:
            return self._fehler(400, f"Ungültiges JSON: {exc}")
        self._beantworten(lambda: self._antwort(weg(rumpf)))

    # -- Statische Dateien --------------------------------------------------

    def _statisch(self, pfad: str) -> None:
        ziel = aufloesen(pfad, self.server.ordner)
        if ziel is None:
            return self._fehler(404, f"Nicht gefunden: {pfad}")

        inhalt = ziel.read_bytes()
        art, _ = mimetypes.guess_type(str(ziel))
        self.send_response(200)
        self.send_header("Content-Type", art or "application/octet-stream")
        self.send_header("Content-Length", str(len(inhalt)))
        # Beim Entwickeln aendert sich die Oberflaeche laufend, also nicht
        # zwischenspeichern. Ausgenommen ist, was sich nie aendert: die
        # mitgelieferten Fremdpakete (KaTeX samt Schriften, Pyodide)
        # -- 13 MB bei jedem Neuladen waeren laestig.
        unveraenderlich = unquote(pfad).lstrip("/").startswith("web/vendor/")
        self.send_header(
            "Cache-Control", "max-age=86400" if unveraenderlich else "no-cache")
        self.end_headers()
        self.wfile.write(inhalt)

    def log_message(self, format: str, *args: Any) -> None:
        # Nur Fehler melden; der Rest waere beim Arbeiten bloss Lärm.
        if args and str(args[1] if len(args) > 1 else "").startswith(("4", "5")):
            super().log_message(format, *args)


class Server(ThreadingHTTPServer):
    """Die Dateien der Oberflaeche, der Rechendienst und die :attr:`wege` dazu."""

    # Unter Windows liesse SO_REUSEADDR einen zweiten Server an denselben
    # Port -- das Ausweichen fiele nie auf. Anderswo erlaubt es nur, einen
    # eben beendeten Port gleich wieder zu nehmen.
    allow_reuse_address = os.name != "nt"

    def __init__(self, adresse: Tuple[str, int],
                 wege: Optional[Mapping[Tuple[str, str], Weg]] = None,
                 ordner: Optional[Mapping[str, Path]] = None) -> None:
        super().__init__(adresse, Handler)
        #: Was er neben den Dateien und dem Rechendienst beantwortet, je
        #: Methode und Pfad, etwa ``("POST", "/programm/hier")``.
        self.wege: Dict[Tuple[str, str], Weg] = dict(wege or {})
        #: Adressen, deren Dateien ausserhalb der Wurzel liegen, etwa
        #: ``{"web/vendor/pyodide": Path(".../pyodide")}`` (:func:`aufloesen`).
        self.ordner: Dict[str, Path] = dict(ordner or {})

    def server_bind(self) -> None:
        """
        Bindet an den Port, ohne den Namen des Rechners zu erfragen:
        ``HTTPServer`` schluege ihn mit ``socket.getfqdn`` im DNS nach -- auf
        manchem Mac Sekunden, beim ersten Server eines Prozesses, und auf den
        Rechnern von GitHub mit Intel so lange, dass das Programm endete,
        bevor die erste Seite kam. Gebraucht wird der Name nirgends.
        """
        socketserver.TCPServer.server_bind(self)
        self.server_name, self.server_port = self.server_address[:2]


def binden(port: int, adresse: str = "127.0.0.1", versuche: int = AUSWEICHEN,
           wege: Optional[Mapping[Tuple[str, str], Weg]] = None,
           ordner: Optional[Mapping[str, Path]] = None) -> Server:
    """
    Der Server am Port ``port`` -- ist er besetzt, am naechsten freien,
    hoechstens ``versuche`` weiter. ``server_address`` sagt, an welchem.
    """
    if not (WURZEL / "web").is_dir():
        raise SystemExit(f"Der Ordner der Oberfläche fehlt: {WURZEL / 'web'}")
    for kandidat in range(port, port + versuche):
        try:
            return Server((adresse, kandidat), wege, ordner)
        except OSError as fehler:
            if fehler.errno != errno.EADDRINUSE or port == 0:
                raise
    raise SystemExit(f"Die Ports {port} bis {port + versuche - 1} sind alle besetzt.")


def starten(port: int = 8080, adresse: str = "127.0.0.1",
            bereit: Callable[[str], None] | None = None) -> None:
    """
    Startet den Server und laeuft, bis er beendet wird. ``bereit`` bekommt
    die Adresse, sobald er seinen Port hat -- der kann nach dem Ausweichen
    ein anderer sein als ``port``.
    """
    server = binden(port, adresse)
    url = f"http://{adresse}:{server.server_address[1]}"
    print(f"OpenCivilToolkitSIA – Oberfläche läuft auf {url}")
    if bereit is not None:
        bereit(url)
    if finde_tex_maschine() is None:
        print("Hinweis: keine TeX-Maschine gefunden, der Bericht bleibt beim .tex.")
    print("Beenden mit Strg+C.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nBeendet.")
    finally:
        server.server_close()


if __name__ == "__main__":
    import argparse

    zerleger = argparse.ArgumentParser(description="Oberfläche für OpenCivilToolkitSIA")
    zerleger.add_argument("--port", type=int, default=8080)
    zerleger.add_argument("--adresse", default="127.0.0.1")
    argumente = zerleger.parse_args()
    starten(argumente.port, argumente.adresse)
