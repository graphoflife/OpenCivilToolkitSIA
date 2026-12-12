---
erzeugt: d46891c934f0
art: modul
tags: [modul]
---
> [!abstract] opencivil/web/server.py
> Schlanker HTTP-Server fuer die Oberflaeche.
> Paket [[opencivil.web]] · [Quelltext](../../opencivil/web/server.py)

## VERANTWORTUNG

Liefert die Dateien der Oberflaeche aus und reicht Anfragen an
[[opencivil.web.dienst]] weiter. Mehr nicht – gerechnet wird ausschliesslich
dort, und zwar von demselben Code, der im Browser unter Pyodide laeuft.

Bewusst nur mit der Standardbibliothek gebaut. Der Rechenkern kommt ohne
Fremdpakete aus; das soll auch fuer den Server gelten, damit das ganze Werkzeug
mit einem blossen `python3` laeuft.


## WARUM ES IHN NEBEN DER BROWSERFASSUNG NOCH GIBT

Mit ihm startet die Oberflaeche sofort, statt erst einige Sekunden auf
Pyodide zu warten; und das Programm auf dem eigenen Rechner haengt an ihn,
was nur dort geht (siehe «Weitere Wege»). Bis 2026-12-10 uebersetzte er auch
einen Bericht zu PDF – seit dem Wegfall des Knopfs «Bericht» fragte die
Oberflaeche nicht mehr danach.


## WURZEL DES DOKUMENTBAUMS

Ausgeliefert wird vom Projektverzeichnis aus, nicht von `web/`. Das ist
Absicht: auf GitHub Pages liegt das Repo genauso im Netz, und die Bruecke im
Browser holt sich die `.py`-Dateien unter `/opencivil/…`. Waere die Wurzel
hier eine andere, haetten die Adressen auf beiden Wegen verschiedene Tiefe –
und genau solche Unterschiede faellt einem erst auf der veroeffentlichten Seite
auf die Fuesse.


## SICHERHEIT

Der Server bindet sich nur an 127.0.0.1. Er ist ein Arbeitsgeraet fuer den
eigenen Rechner, nicht fuer ein Netz. Ausgeliefert werden nur die in
[[opencivil.web.server#Konstanten|OEFFENTLICH]] genannten Ordner, und Pfadausbrueche sind geprueft.

Andere Webseiten im selben Browser kommen nicht an ihn heran
([[opencivil.web.server#abgewiesen|abgewiesen]]): eine Anfrage unter einem anderen Namen als 127.0.0.1
oder localhost weist er ab – sonst gaebe sich eine fremde Seite, deren
Name auf 127.0.0.1 zeigt, als diese aus –, und ein POST einer anderen
Seite ebenso: sonst liesse jede Webseite ihn rechnen, und im Programm den
Arbeitsstand ueberschreiben oder eine Fassung holen.


## PORT

Ist der gewuenschte Port besetzt, nimmt er den naechsten freien
([[opencivil.web.server#binden|binden]]) und sagt, welchen.


## WEITERE WEGE

Was er neben den Dateien und dem Rechendienst beantwortet, bekommt er beim
Start ([[opencivil.web.server#Server|Server.wege]]) – das Programm auf dem eigenen Rechner
([[opencivil.programm]]) haengt so seine an. Der Server selbst weiss
nichts davon. Ebenso, wenn eine Adresse auf einen Ordner ausserhalb der
Wurzel zeigt ([[opencivil.web.server#Server|Server.ordner]]): im Paket des Programms liegt Pyodide
neben dem Programm, nicht darin.


## AUFRUF


```
python3 start_ui.py
# oder
python3 -m opencivil.web.server --port 8080
```

## Inhalt

### _in_sprache

```python
def _in_sprache(weg: Weg, sprache: str) -> Weg
```

Ein eigener Weg mit seiner Antwort in `sprache`, uebersetzt am Ausgang
wie die des Rechendienstes ([[opencivil.web.dienst#bearbeite|bearbeite]]) –
etwa die Saetze, mit denen das Programm seine Einstellungen zeigt. Eine
Sprache, die das Werkzeug nicht kennt, ist eine falsche Anfrage.

### aufloesen

```python
def aufloesen(pfad: str, ordner: Optional[Mapping[str, Path]]=None) -> Path | None
```

Wandelt eine Adresse in eine Datei – oder `None`, wenn sie nicht darf.

Erlaubt ist nur, was in [[opencivil.web.server#Konstanten|OEFFENTLICH]] und
[[opencivil.web.server#Konstanten|OEFFENTLICHE_DATEIEN]] steht. Alles andere im Projektverzeichnis –
`daten/`, `.git/`, `tests/` – bleibt draussen, auch wenn der Server
ohnehin nur auf 127.0.0.1 horcht. Beginnt die Adresse mit einem Schluessel
von `ordner`, etwa `web/vendor/pyodide`, liegt die Datei in dessen
Ordner statt unter der Wurzel – mit denselben Pruefungen.

Die Adresse kommt verschluesselt: «Statische Höhe.md» als
`Statische%20H%C3%B6he.md`. Erst entschluesselt, dann geprueft – sonst
fiele ein `%2E%2E` an der Pruefung auf `..` vorbei.

### abgewiesen

```python
def abgewiesen(adresse: str, methode: str, kopf: Mapping[str, str]) -> str
```

Warum eine Anfrage abgewiesen wird – leer, wenn sie darf. `adresse`
ist die, an die der Server gebunden ist, `kopf` die Kopfzeilen der
Anfrage.

Hoert er nur auf dem eigenen Rechner, muss die Anfrage ihn unter einem
seiner Namen meinen ([[opencivil.web.server#Konstanten|EIGENE_NAMEN]]). Ein POST muss von seiner
eigenen Seite kommen: Browser nennen die Herkunft (`Origin`), und die
muss die Adresse sein, unter der er gefragt wird. Wo sie fehlt, fragt
kein Browser – etwa ein Skript auf dem Rechner, das ohnehin alles kann.

### _hostname

```python
def _hostname(host: str) -> str
```

«127.0.0.1:8080» -> «127.0.0.1», «[::1]:8080» -> «::1».

### Handler

```python
class Handler(BaseHTTPRequestHandler)
```

- `server_version = 'OpenCivilToolkitSIA'`
- `protocol_version = 'HTTP/1.1'`

#### Handler._darf

```python
def _darf(self) -> bool
```

Weist ab, was nicht darf ([[opencivil.web.server#abgewiesen|abgewiesen]]) – True, wenn die Anfrage darf.

#### Handler._weg

```python
def _weg(self, adresse: ParseResult) -> Optional[Weg]
```

Wer die Anfrage beantwortet: ein Weg des Servers ([[opencivil.web.server#Server|Server.wege]])
oder unter `/api/` der Rechendienst – beide in der Sprache aus
`?sprache=…` ([[opencivil.web.server#_in_sprache|_in_sprache]]); `None` fuer alles andere, bei
GET eine Datei.

#### Handler.do_GET

```python
def do_GET(self) -> None
```

#### Handler.do_POST

```python
def do_POST(self) -> None
```

#### Handler.log_message

```python
def log_message(self, format: str, *args: Any) -> None
```

### Server

```python
class Server(ThreadingHTTPServer)
```

Die Dateien der Oberflaeche, der Rechendienst und die [[opencivil.web.server#Server|wege]] dazu.

- `allow_reuse_address = os.name != 'nt'`

#### Server.server_bind

```python
def server_bind(self) -> None
```

Bindet an den Port, ohne den Namen des Rechners zu erfragen:
`HTTPServer` schluege ihn mit `socket.getfqdn` im DNS nach – auf
manchem Mac Sekunden, beim ersten Server eines Prozesses, und auf den
Rechnern von GitHub mit Intel so lange, dass das Programm endete,
bevor die erste Seite kam. Gebraucht wird der Name nirgends.

### binden

```python
def binden(port: int, adresse: str='127.0.0.1', versuche: int=AUSWEICHEN, wege: Optional[Mapping[Tuple[str, str], Weg]]=None, ordner: Optional[Mapping[str, Path]]=None) -> Server
```

Der Server am Port `port` – ist er besetzt, am naechsten freien,
hoechstens `versuche` weiter. `server_address` sagt, an welchem.

### starten

```python
def starten(port: int=8080, adresse: str='127.0.0.1', bereit: Callable[[str], None] | None=None) -> None
```

Startet den Server und laeuft, bis er beendet wird. `bereit` bekommt
die Adresse, sobald er seinen Port hat – der kann nach dem Ausweichen
ein anderer sein als `port`.


## Konstanten

- `WURZEL = Path(__file__).resolve().parents[2]`
- `AUSGABE_ORDNER = WURZEL / 'ausgabe'`
- `OEFFENTLICH = ('web', 'opencivil', 'notizbuch')` – Was aus dem Projektverzeichnis ins Netz darf. `opencivil` muss dabei sein: das Notizbuch verweist je Modul auf seinen Quelltext; `notizbuch` zeigt die Oberflaeche unter «Dokumentation».
- `OEFFENTLICHE_DATEIEN = ('index.html', 'favicon.ico')` – Einzelne Dateien im Wurzelverzeichnis, die ebenfalls ausgeliefert werden.
- `EIGENE_NAMEN = ('127.0.0.1', 'localhost', '::1')` – Unter welchen Namen der Server erreichbar ist, solange er nur auf dem eigenen Rechner hoert.
- `AUSWEICHEN = 20` – Wie viele Ports nach dem gewuenschten er versucht, wenn dieser besetzt ist.
- `Weg = Callable[[Any], dienst.Antwort]` – Ein Weg neben dem Rechendienst ([[opencivil.web.server#Server|Server.wege]]): bekommt den Rumpf der Anfrage als JSON – bei GET `{}` – und antwortet wie der Dienst.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.web.dienst]]
- [[opencivil.web.umschlag]]

## Gebraucht von

- [[opencivil.programm.einstellungen]]
- [[opencivil.programm.starter]]
