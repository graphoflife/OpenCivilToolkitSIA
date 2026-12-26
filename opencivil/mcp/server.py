"""
opencivil/mcp/server.py -- das Protokoll: JSON-RPC 2.0 ueber stdin und stdout.

VERANTWORTUNG:
Wie eine Anfrage ankommt und ihre Antwort hinausgeht -- eine Nachricht je
Zeile, wie MCP es fuer stdio vorsieht. Der Server kennt ``initialize``,
``ping``, ``tools/list`` und ``tools/call``; eine Mitteilung (ohne ``id``)
beantwortet er nicht. Was ein Werkzeug tut, steht in
:mod:`opencivil.mcp.werkzeuge`.

STDOUT GEHOERT DEM PROTOKOLL:
Waehrend der Server laeuft, schreibt ``print`` nach stderr: eine Zeile, die
ein Baustein des Kerns ausgibt, zerbraeche sonst die naechste Nachricht.
"""

from __future__ import annotations

import json
import sys
import traceback
from typing import IO, Any, Callable, Dict, Optional

from opencivil.core.sprache import SPRACHEN, T, auf, aufgezaehlt, meldung_von
from opencivil.fassung import FASSUNG
from opencivil.mcp.sitzung import Sitzung
from opencivil.programm import merken, pfade
from opencivil.mcp.werkzeuge import WERKZEUGE
from opencivil.projekt.aufbau import BAUTEILE

#: Die Fassungen des Protokolls, die der Server spricht, die neueste zuerst.
FASSUNGEN = ("2025-06-18", "2025-03-26", "2024-11-05")

#: Was ``initialize`` ueber den Server sagt -- mit der Fassung des Werkzeugs
#: (:mod:`opencivil.fassung`).
SERVER = {"name": "opencivil", "title": "OpenCivilToolkitSIA", "version": FASSUNG}

#: Was eine KI vor dem ersten Werkzeug wissen sollte -- ``instructions`` von
#: ``initialize``. Die Apps kommen aus :data:`BAUTEILE`: bis 2026-12-10 stand
#: hier eine Liste von Hand, und ihr fehlten vier der dreizehn.
ANLEITUNG = f"""\
OpenCivilToolkitSIA rechnet Bauteile nach den Normen des SIA, je Art in einer App: \
{aufgezaehlt([art.eintrag.BEZEICHNUNG for art in BAUTEILE])}. Jede Rechnung schreibt ihre \
Herleitung selbst.

Eine Projektdatei ist eine Mappe mit einem oder mehreren Projekten. Ein Projekt hat \
Materialien und je App Einträge, dazu in jeder App eine Sandbox zum Ausprobieren: sie kommt \
nicht in den Bericht, lässt sich nicht löschen, nur zurücksetzen. Ein Einzel- oder \
Streifenfundament bringt seinen Grundbruch und je Kombination des Gebrauchs eine Setzung mit, \
eine Stützmauer ihren Grundbruch und eine Setzung: sie stehen in deren Apps, nur zum Lesen; \
ändern lässt sie das Fundament oder die Mauer, eintrag_kopieren macht eine freie Kopie.

Eine Verbindung hat ihre Kombinationen von Hand, unter kombinationen, und dazu die aus einem \
Balkensystem: von_stabenden nennt das System und die Stäbe, an deren Anfang (anfaenge) oder Ende \
(enden) sie sitzt. Ihre Masse stehen unter dem Namen ihrer art; ein Stab oder ein Rohr an einem Knotenblech \
trägt nur N. Was eine Verbindung nicht prüft, sagt ihre Herleitung unter «Nicht geprüft»; \
ein Nachweis, für den die Norm keine Formel gibt, ist nicht erfüllt, sondern offen, mit seinem \
Grund. Ein stahlknoten fasst Verbindungen an derselben Stütze zusammen: seine anschluesse nennen \
je die Kennung einer Verbindung, ihre seite und ihre Höhe z; seine Kombinationen gelten in der \
Stütze über ihm und finden die der Anschlüsse am gleichen Namen. Ein Stützenfuss nimmt mit \
vom_knoten, unter dem Namen seiner art, was unter einem solchen Knoten in der Stütze bleibt: knoten \
ist seine Kennung, z die Höhe der Unterkante der Fussplatte im Mass des Knotens. Ein freierknoten \
hat teile, je mit eigener kennung, Stäbe oder Bleche: x, y, z sind der Anfang ihrer Achse in mm, x nach \
rechts, z nach oben, neigung und drehung ihre Richtung. fugen verbinden je teil und an, mit art naht oder \
schrauben, und nur, wo beide sich berühren. gehalten nennt das Ende, das alles aufnimmt, last das, an dem die \
Kombinationen wirken, mit weg vor dem Ende, etwa bis zum Gelenk; kraefte sind die an anderen Enden.

In Balkensystem, Decke und Mauerwerk sagt jeder Lastfall mit einwirkung, was er ist; mit \
automatisch = true bilden sich daraus alle Kombinationen nach SIA 260. Sie stehen nicht unter \
kombinationen – dort sind die von Hand, die daneben zählen –, sondern mit ihren Beiwerten in \
der Herleitung.

Ablauf: datei_oeffnen oder datei_neu → eintraege → felder (Einheit und Grenzen je Feld) → \
eintrag_anlegen, eintrag_aendern → rechnen → datei_speichern. Jede Änderung prüft der Kern \
sofort; was er nicht lesen kann, ändert nichts, und seine Meldung kommt unverändert zurück. \
Python-Skripte der App «Python» führt dieser Zugang nicht aus."""

#: Die Fehler von JSON-RPC 2.0, die der Server meldet.
UNLESBAR, UNGUELTIG, UNBEKANNT, FALSCHE_PARAMETER, INNEN = -32700, -32600, -32601, -32602, -32603


class Protokollfehler(Exception):
    """Ein Fehler von JSON-RPC, mit seinem Code -- anders als der Fehler eines Werkzeugs."""

    def __init__(self, code: int, meldung: str) -> None:   # ein Satz, übersetzt in _fehler
        super().__init__(meldung)
        self.code = code


def eingestellte_sprache() -> str:
    """
    Die Sprache, die der Benutzer im Programm gewaehlt hat, aus dessen
    Einstellungen (:func:`opencivil.programm.pfade.einstellungen`) -- ohne
    Einstellung, oder mit einer Sprache, die das Werkzeug nicht kennt,
    Deutsch.
    """
    sprache = merken.lesen(pfade.einstellungen() / pfade.EINSTELLUNGEN).get("sprache")
    return sprache if isinstance(sprache, str) and sprache in SPRACHEN else "de"


class Server:
    """
    Beantwortet die Nachrichten einer Verbindung, mit einer Sitzung fuer alle
    Werkzeuge. ``sprache`` sagt vor jedem Werkzeug, in welcher Sprache es
    antwortet: je Aufruf gefragt, gilt ein Wechsel auf der Seite ab dem
    naechsten, ohne Claude neu zu starten.
    """

    def __init__(self, sprache: Callable[[], str] = eingestellte_sprache) -> None:
        self.sitzung = Sitzung()
        self.sprache = sprache
        self.methoden: Dict[str, Callable[[Dict[str, Any]], Dict[str, Any]]] = {
            "initialize": self._beginnen,
            "ping": lambda _parameter: {},
            "tools/list": lambda _parameter: {"tools": [w.verzeichnis() for w in WERKZEUGE.values()]},
            "tools/call": self._aufrufen,
        }

    def antwort(self, nachricht: Any) -> Optional[Any]:
        """Die Antwort auf eine Nachricht -- auf einen Stapel die Liste der Antworten, auf eine Mitteilung keine."""
        if isinstance(nachricht, list):
            if not nachricht:
                return self._fehler(None, UNGUELTIG, T("Ein leerer Stapel ist keine Anfrage."))
            antworten = [a for a in map(self._einzeln, nachricht) if a is not None]
            return antworten or None
        return self._einzeln(nachricht)

    def _einzeln(self, nachricht: Any) -> Optional[Dict[str, Any]]:
        if not isinstance(nachricht, dict) or nachricht.get("jsonrpc") != "2.0":
            return self._fehler(None, UNGUELTIG,
                               T("Eine Nachricht ist ein Objekt mit «jsonrpc»: «2.0»."))
        if "method" not in nachricht:
            return None   # eine Antwort des Programms auf der anderen Seite -- der Server fragt nie
        kennung = nachricht.get("id")
        methode = self.methoden.get(nachricht["method"])
        if "id" not in nachricht:
            return None   # eine Mitteilung: notifications/initialized, notifications/cancelled
        try:
            if methode is None:
                raise Protokollfehler(UNBEKANNT, T("Eine Methode «{methode}» kennt dieser Server "
                                                   "nicht.", methode=nachricht["method"]))
            parameter = nachricht.get("params") or {}
            if not isinstance(parameter, dict):
                raise Protokollfehler(FALSCHE_PARAMETER, T("«params» ist ein Objekt."))
            return {"jsonrpc": "2.0", "id": kennung, "result": methode(parameter)}
        except Protokollfehler as fehler:
            return self._fehler(kennung, fehler.code, meldung_von(fehler))
        except Exception as fehler:  # noqa: BLE001 -- eine Anfrage bleibt nie ohne Antwort
            traceback.print_exc()
            return self._fehler(kennung, INNEN, f"{type(fehler).__name__}: {fehler}")

    def _beginnen(self, parameter: Dict[str, Any]) -> Dict[str, Any]:
        """``initialize``: die Fassung des Programms, wenn der Server sie spricht, sonst seine neueste."""
        gewuenscht = parameter.get("protocolVersion")
        return {"protocolVersion": gewuenscht if gewuenscht in FASSUNGEN else FASSUNGEN[0],
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": SERVER, "instructions": ANLEITUNG}

    def _aufrufen(self, parameter: Dict[str, Any]) -> Dict[str, Any]:
        werkzeug = WERKZEUGE.get(parameter.get("name"))
        if werkzeug is None:
            raise Protokollfehler(FALSCHE_PARAMETER,
                                  T("Ein Werkzeug «{name}» gibt es nicht. Möglich sind: {namen}.",
                                    name=parameter.get("name"), namen=", ".join(WERKZEUGE)))
        self.sitzung.sprache = self.sprache()
        return werkzeug.aufrufen(self.sitzung, parameter.get("arguments") or {})

    def _fehler(self, kennung: Any, code: int, meldung: str) -> Dict[str, Any]:
        """Ein Fehler von JSON-RPC, sein Satz in der eingestellten Sprache."""
        return {"jsonrpc": "2.0", "id": kennung,
                "error": {"code": code, "message": auf(meldung, self.sprache())}}


def bedienen(eingabe: IO[bytes], ausgabe: IO[bytes]) -> None:
    """
    Liest Nachrichten aus ``eingabe``, Zeile fuer Zeile, und schreibt jede
    Antwort als eine Zeile nach ``ausgabe``.
    """
    server = Server()
    for zeile in eingabe:
        if not zeile.strip():
            continue
        try:
            nachricht = json.loads(zeile)
        except ValueError as fehler:      # auch kein UTF-8
            antwort: Any = server._fehler(None, UNLESBAR, T("Kein JSON: {fehler}.", fehler=str(fehler)))
        else:
            antwort = server.antwort(nachricht)
        if antwort is not None:
            ausgabe.write(json.dumps(antwort, ensure_ascii=False).encode("utf-8") + b"\n")
            ausgabe.flush()


def main() -> None:
    """``python3 -m opencivil.mcp``: bedient stdin und stdout, bis stdin endet."""
    ausgabe = sys.stdout.buffer
    sys.stdout = sys.stderr
    try:
        bedienen(sys.stdin.buffer, ausgabe)
    except KeyboardInterrupt:
        pass
