---
erzeugt: 34ccd00161ef
art: modul
tags: [modul]
---
> [!abstract] opencivil/programm/system.py
> was das Programm je System anders macht.
> Paket [[opencivil.programm]] · [Quelltext](../../opencivil/programm/system.py)

## VERANTWORTUNG

Je System ein Objekt – [[opencivil.programm.system#Konstanten|LINUX]], [[opencivil.programm.system#Konstanten|WINDOWS]] und [[opencivil.programm.system#Konstanten|MAC]] – mit
allem, worin sich die Systeme fuer das Programm unterscheiden:

- die Ordner im Benutzerordner: wo Programme ihren Zustand und ihre
  Einstellungen ablegen ([[opencivil.programm.system#System|System.zustand]], [[opencivil.programm.system#System|System.einstellungen]]),
  wo die Dokumente liegen ([[opencivil.programm.system#System.dokumente|System.dokumente]]), wo das Menue seine
  Eintraege sucht ([[opencivil.programm.system#System.programme|System.programme]]) und Claude Desktop seine
  Einstellungen hat ([[opencivil.programm.system#System.claude_datei|System.claude_datei]]);
- was im Paket liegt: das Python, die Starter und das Zeichen fuer das Menue;
- wie Claude den Zugang fuer MCP startet ([[opencivil.programm.system#System.zugang|System.zugang]]) und wie eine
  Befehlszeile im Terminal des Systems aussieht ([[opencivil.programm.system#System.befehlszeile|System.befehlszeile]]);
- welche Browser ein eigenes Fenster oeffnen ([[opencivil.programm.system#System.browser|System.browser]],
  [[opencivil.programm.system#System.fenster|System.fenster]]).

Welches gilt, sagt [[opencivil.programm.system#welches|welches]]. Wer etwas je System braucht, fragt das
Objekt und nicht nach seinem Namen. Ein Test stellt ein anderes System ein,
indem er [[opencivil.programm.system#welches|welches]] ersetzt. Bis 2026-12-11 war das System ein Wort:
sechs Module fragten an 27 Stellen mit `if` danach, und vier Tabellen
hielten je System einen Wert.

Nur was das System selbst tun muss – eine Datei sperren
([[opencivil.programm.sperre|sperre]]), eine Verknuepfung schreiben
([[opencivil.programm.windows|windows]]) –, fragt das System, auf dem Python
wirklich laeuft, und nicht hier: das laesst sich nicht vortaeuschen. Es
pruefen die Rechner von GitHub, bei jeder Freigabe auf jedem System
(`.github/workflows/freigabe.yml`); dort fragt auch die Probe des Pakets
nach dem System, wo sie tut, was nur es kann (`werkzeug/paketprobe.py`).

Was weder Windows noch macOS ist, etwa ein BSD, gilt als Linux: dieselben
Ordner nach XDG, dasselbe Menue.

## Inhalt

### Ort

```python
@dataclass(frozen=True)
class Ort
```

Ein Ordner im Benutzerordner: wohin die Umgebungsvariable `variable`
zeigt – fehlt sie oder ist ihr Pfad nicht absolut, `~/unter`, wie die
Spezifikation von XDG es will und wie es unter Windows `%APPDATA%`
meint. Ohne Variable immer `~/unter`.

- `variable: Optional[str]`
- `unter: str`

#### Ort.pfad

```python
def pfad(self) -> Path
```

### System

```python
@dataclass(frozen=True)
class System
```

Ein System, wie das Programm es kennt (Dateikopf). Die Pfade im Paket
stehen vom Paketordner aus, mit «/». Was eine Methode hier tut, gilt,
wo ein System es nicht anders macht.

- `name: str` – Wie es heisst: «linux», «windows» oder «mac».
- `zustand: Ort` – Wo Programme festhalten, was nur diesen Rechner angeht – das Programm etwa, ob und wo es laeuft –, und wo sie sich merken, was der Benutzer eingestellt hat.
- `einstellungen: Ort`
- `python: str` – Im Paket: das Python, und das, das ohne Konsole startet – wo es keine Konsole gibt, dasselbe.
- `python_ohne_konsole: str`
- `zeichen: str` – Im Paket: das Zeichen fuer das Menue, in dem Format, das das Menue liest.
- `doppelklick: str` – Im Paket: der Starter fuer den Doppelklick, der fuer MCP, und andere, die einer von ihnen ruft.
- `mcp: str`
- `weitere_starter: Tuple[str, ...] = ()`
- `zeilenende: str = '\n'` – Wie eine Textdatei im Paket endet, und ob ein Starter das Recht zum Ausfuehren braucht: Windows liest Stapeldateien mit CRLF und fragt nicht nach dem Recht.
- `ausfuehrbar: bool = True`

#### System.starter

```python
@property
def starter(self) -> Tuple[str, ...]
```

Alle Starter im Paket, sortiert.

#### System.orte

```python
def orte(self) -> Tuple[Ort, ...]
```

Jeder Ort, den das Programm auf dem System fragt – eine Pruefung in
einem leeren Benutzerordner setzt ihre Variablen
(`werkzeug/paketprobe.py`).

#### System.dokumente

```python
def dokumente(self) -> Path
```

Der Ordner der Dokumente des Benutzers.

#### System.programme

```python
def programme(self) -> Path
```

Der Ordner, in dem das Menue der Programme seine Eintraege sucht.

#### System.claude_datei

```python
def claude_datei(self) -> Path
```

Die Einstellungen von Claude Desktop: wo jedes Programm sie ablegt.

#### System.zugang

```python
def zugang(self, paket: PurePath) -> Dict[str, Any]
```

Wie Claude den Zugang fuer MCP des Pakets in `paket` startet: mit seinem Starter.

#### System.zugang_startet

```python
@property
def zugang_startet(self) -> str
```

Was der Zugang startet, vom Paketordner aus – daran erkennt das Programm sein Paket.

#### System.befehlszeile

```python
def befehlszeile(self, befehl: List[str]) -> str
```

`befehl` als Zeile fuer ein Terminal des Systems.

#### System.browser

```python
def browser(self) -> List[str]
```

Die Browser, die ein eigenes Fenster koennen, in der Reihenfolge der Suche.

#### System.fenster

```python
def fenster(self, browser: str, adresse: str) -> List[str]
```

Der Befehl, der `adresse` mit dem `browser` in einem eigenen Fenster oeffnet.

### _Linux

```python
@dataclass(frozen=True)
class _Linux(System)
```

Die Ordner nach der XDG Base Directory Specification, die Dokumente nach
`user-dirs.dirs`, das Menue nach der Desktop Entry Specification. Die
Browser findet es ueber ihren Befehl.

#### _Linux.dokumente

```python
def dokumente(self) -> Path
```

Welcher Ordner das ist, sagt `XDG_DOCUMENTS_DIR` in `user-dirs.dirs`
bei den Einstellungen – auf einem deutschen Linux meist «Dokumente».
Dort steht er als `"$HOME/…"` oder als absoluter Pfad. Nur
`"$HOME"` heisst: abgeschaltet, er ist der Benutzerordner selbst (so
liest es auch GLib). Fehlt er, `~/Documents`.

#### _Linux.programme

```python
def programme(self) -> Path
```

#### _Linux.orte

```python
def orte(self) -> Tuple[Ort, ...]
```

#### _Linux.browser

```python
def browser(self) -> List[str]
```

### _Windows

```python
@dataclass(frozen=True)
class _Windows(System)
```

Der Zustand bleibt auf diesem Rechner (`%LOCALAPPDATA%`), die
Einstellungen wandern mit dem Benutzer von Rechner zu Rechner
(`%APPDATA%`). Menue und Claude starten das Python des Pakets selbst
([[opencivil.programm.paketordner#aufruf|aufruf]]): einen Starter `.cmd`
startete nicht jedes Programm ohne eine Konsole dazwischen. Die Browser
liegen an ihren gewohnten Orten; Edge ist immer da.

#### _Windows.dokumente

```python
def dokumente(self) -> Path
```

Die Dokumente, wie das System sie nennt – auch wo OneDrive sie haelt.

#### _Windows.programme

```python
def programme(self) -> Path
```

#### _Windows.claude_datei

```python
def claude_datei(self) -> Path
```

Claude aus dem Microsoft Store hat einen eigenen Ordner unter
`%LOCALAPPDATA%\Packages`, wo auch der Zustand liegt – nach
Vorgabe, nicht nachgeschlagen: gibt es ihn, gilt er.

#### _Windows.zugang

```python
def zugang(self, paket: PurePath) -> Dict[str, Any]
```

#### _Windows.zugang_startet

```python
@property
def zugang_startet(self) -> str
```

#### _Windows.befehlszeile

```python
def befehlszeile(self, befehl: List[str]) -> str
```

#### _Windows.browser

```python
def browser(self) -> List[str]
```

Chrome, Chromium, Edge und Brave – fuer alle oder nur fuer diesen Benutzer.

### _Mac

```python
@dataclass(frozen=True)
class _Mac(System)
```

Zustand und Einstellungen beide unter `~/Library/Application Support`;
die Dateien darin heissen verschieden. Ins Menue kommt ein kleines
Programm unter `~/Applications`. Die Browser sind Programme, die
`open` startet: einer, der schon laeuft, oeffnet dann nur das Fenster.

#### _Mac.programme

```python
def programme(self) -> Path
```

#### _Mac.browser

```python
def browser(self) -> List[str]
```

Fuer alle und fuer diesen Benutzer – Pfade des Mac, mit «/», auch wo
ein Test die Regel auf einem anderen System prueft.

#### _Mac.fenster

```python
def fenster(self, browser: str, adresse: str) -> List[str]
```

### welches

```python
def welches() -> System
```

Das System, auf dem das Programm laeuft: [[opencivil.programm.system#Konstanten|LINUX]], [[opencivil.programm.system#Konstanten|WINDOWS]] oder [[opencivil.programm.system#Konstanten|MAC]].


## Konstanten

- `CLAUDE_DATEI = 'claude_desktop_config.json'` – Die Einstellungen von Claude Desktop, in ihrem Ordner.
- `CHROMIUM = ('google-chrome', 'google-chrome-stable', 'chromium', 'chromium-brows…` – Unter Linux: die Befehle der Browser aus der Familie von Chromium, die ein eigenes Fenster koennen, in der Reihenfolge, in der sie gesucht werden.
- `MAC_PROGRAMME = ('Google Chrome.app', 'Chromium.app', 'Microsoft Edge.app', 'Brave Br…` – Auf dem Mac: dieselben als Programme, in derselben Reihenfolge.
- `XDG_DATEN = Ort('XDG_DATA_HOME', '.local/share')` – Unter Linux: wo Programme ablegen, was dem Benutzer gehoert – darin sucht das Menue seine Eintraege.
- `LINUX = _Linux(name='linux', zustand=Ort('XDG_STATE_HOME', '.local/state'), e…`
- `WINDOWS = _Windows(name='windows', zustand=Ort('LOCALAPPDATA', 'AppData/Local')…`
- `MAC = _Mac(name='mac', zustand=Ort(None, 'Library/Application Support'), ei…` – Auf dem Mac ruft der Starter fuer den Doppelklick den fuers Terminal, `OpenCivil`, wie das Programm im Ordner Programme.

## Braucht

- [[opencivil.programm.paketordner]]
- [[opencivil.programm.windows]]

## Gebraucht von

- [[opencivil.programm.einrichtung]]
- [[opencivil.programm.fenster]]
- [[opencivil.programm.menue]]
- [[opencivil.programm.pfade]]
