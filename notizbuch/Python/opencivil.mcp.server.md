---
erzeugt: 2e644fa03cf7
art: modul
tags: [modul]
---
> [!abstract] opencivil/mcp/server.py
> das Protokoll: JSON-RPC 2.0 ueber stdin und stdout.
> Paket [[opencivil.mcp]] · [Quelltext](../../opencivil/mcp/server.py)

## VERANTWORTUNG

Wie eine Anfrage ankommt und ihre Antwort hinausgeht – eine Nachricht je
Zeile, wie MCP es fuer stdio vorsieht. Der Server kennt `initialize`,
`ping`, `tools/list` und `tools/call`; eine Mitteilung (ohne `id`)
beantwortet er nicht. Was ein Werkzeug tut, steht in
[[opencivil.mcp.werkzeuge]].


## STDOUT GEHOERT DEM PROTOKOLL

Waehrend der Server laeuft, schreibt `print` nach stderr: eine Zeile, die
ein Baustein des Kerns ausgibt, zerbraeche sonst die naechste Nachricht.

## Inhalt

### Protokollfehler

```python
class Protokollfehler(Exception)
```

Ein Fehler von JSON-RPC, mit seinem Code – anders als der Fehler eines Werkzeugs.

### eingestellte_sprache

```python
def eingestellte_sprache() -> str
```

Die Sprache, die der Benutzer im Programm gewaehlt hat, aus dessen
Einstellungen ([[opencivil.programm.pfade#einstellungen|opencivil.programm.pfade.einstellungen]]) – ohne
Einstellung, oder mit einer Sprache, die das Werkzeug nicht kennt,
Deutsch.

### Server

```python
class Server
```

Beantwortet die Nachrichten einer Verbindung, mit einer Sitzung fuer alle
Werkzeuge. `sprache` sagt vor jedem Werkzeug, in welcher Sprache es
antwortet: je Aufruf gefragt, gilt ein Wechsel auf der Seite ab dem
naechsten, ohne Claude neu zu starten.

#### Server.antwort

```python
def antwort(self, nachricht: Any) -> Optional[Any]
```

Die Antwort auf eine Nachricht – auf einen Stapel die Liste der Antworten, auf eine Mitteilung keine.

#### Server._beginnen

```python
def _beginnen(self, parameter: Dict[str, Any]) -> Dict[str, Any]
```

`initialize`: die Fassung des Programms, wenn der Server sie spricht, sonst seine neueste.

#### Server._fehler

```python
def _fehler(self, kennung: Any, code: int, meldung: str) -> Dict[str, Any]
```

Ein Fehler von JSON-RPC, sein Satz in der eingestellten Sprache.

### bedienen

```python
def bedienen(eingabe: IO[bytes], ausgabe: IO[bytes]) -> None
```

Liest Nachrichten aus `eingabe`, Zeile fuer Zeile, und schreibt jede
Antwort als eine Zeile nach `ausgabe`.

### main

```python
def main() -> None
```

`python3 -m opencivil.mcp`: bedient stdin und stdout, bis stdin endet.


## Konstanten

- `FASSUNGEN = ('2025-06-18', '2025-03-26', '2024-11-05')` – Die Fassungen des Protokolls, die der Server spricht, die neueste zuerst.
- `SERVER = {'name': 'opencivil', 'title': 'OpenCivilToolkitSIA', 'version': FASS…` – Was `initialize` ueber den Server sagt – mit der Fassung des Werkzeugs ([[opencivil.fassung]]).
- `ANLEITUNG = f'OpenCivilToolkitSIA rechnet Bauteile nach den Normen des SIA, je Ar…` – Was eine KI vor dem ersten Werkzeug wissen sollte – `instructions` von `initialize`. Die Apps kommen aus [[opencivil.projekt.aufbau#Konstanten|BAUTEILE]]: bis 2026-12-10 stand hier eine Liste von Hand, und ihr fehlten vier der dreizehn.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.fassung]]
- [[opencivil.mcp.sitzung]]
- [[opencivil.mcp.werkzeuge]]
- [[opencivil.programm.merken]]
- [[opencivil.programm.pfade]]
- [[opencivil.projekt.aufbau]]

## Gebraucht von

- [[opencivil.mcp.__main__]]
- [[opencivil.programm.einrichtung]]
