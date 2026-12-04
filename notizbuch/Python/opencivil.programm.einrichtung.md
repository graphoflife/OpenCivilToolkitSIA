---
erzeugt: cc501daf8768
art: modul
tags: [modul]
---
> [!abstract] opencivil/programm/einrichtung.py
> das Programm im Menue und in Claude Desktop.
> Paket [[opencivil.programm]] · [Quelltext](../../opencivil/programm/einrichtung.py)

## VERANTWORTUNG

Was das Paket fuer Linux (`werkzeug/paket.py`) auf dem Rechner einrichtet,
damit man es findet: einen Eintrag im Menue der Programme und den Zugang fuer
Claude Desktop. Beides nur auf Wunsch – beim ersten Start fragt die Seite
einmal, in den Einstellungen schaltet man um (`web/js/einrichtung.js`) –
und nur aus dem Paket: nur dort gibt es Starter, auf die ein Eintrag zeigen
kann ([[opencivil.programm.einrichtung#paket|paket]]). Fuer Claude Code nennt es die Zeile, die den Zugang
eintraegt; dessen Einstellungen fasst das Programm nicht an.

Was eingerichtet ist, steht in den Dateien selbst und nicht in einer Liste
daneben: ob das Programm im Menue steht, sagt dessen Datei, ob Claude es
kennt, die Einstellungen von Claude. Selbst merkt sich das Programm nur, ob
es beim ersten Start schon gefragt hat.


## DIE EINSTELLUNGEN VON CLAUDE GEHOEREN DEM BENUTZER

Das Programm aendert darin nur seinen Zugang – «opencivil» unter
«mcpServers» – und laesst alles andere stehen. Vor jeder Aenderung legt es
die Datei daneben ([[opencivil.projekt.datei#beiseitelegen|beiseitelegen]]), und die
neue behaelt ihre Rechte. Was es darin nicht lesen kann, aendert es nicht.


## UMGEZOGEN

Liegt das Paket nicht mehr, wo es beim Einrichten lag, zeigen seine Eintraege
ins Leere: das Menue blendet seinen aus, Claude findet den Zugang nicht. Beim
Start zieht das Programm sie nach ([[opencivil.programm.einrichtung#Einrichtung.nachziehen|Einrichtung.nachziehen]]) – nur
seine eigenen, und nur, wo es ihr Ziel nicht mehr gibt: ein zweites Paket,
das noch daliegt, behaelt sie.

## Inhalt

### claude_code_zeile

```python
def claude_code_zeile(mcp: str) -> str
```

Die Zeile, die den Zugang `mcp` in Claude Code eintraegt – fuer alle Projekte.

### paket

```python
def paket(code: Path=Path(__file__).resolve().parents[2]) -> Optional[Path]
```

Der Ordner des Pakets, aus dem das Programm laeuft – `None` aus dem
Quellcode. Im Paket liegt der Code (`code`, der Ordner mit
`opencivil`) im Ordner [[opencivil.programm.einrichtung#Konstanten|PROGRAMM]], daneben die beiden Starter.

### Einrichtung

```python
@dataclass
class Einrichtung
```

Was das Paket in `paket` einrichtet, und wo: den Eintrag im Menue
(`menue`), den Zugang in den Einstellungen von Claude Desktop
(`claude`), und wo es sich merkt, ob es gefragt hat
(`einstellungen`). Die Orte nach XDG gibt [[opencivil.programm.einrichtung#Einrichtung.fuer|fuer]]; ein Test nimmt
leere Ordner.

- `paket: Path`
- `menue: Path`
- `claude: Path`
- `einstellungen: Path`
- `nachgezogen: List[str] = field(default_factory=list)` – Was [[opencivil.programm.einrichtung#Einrichtung.nachziehen|nachziehen]] beim Start nachgezogen hat, bis die Seite es gezeigt hat.

#### Einrichtung.fuer

```python
@classmethod
def fuer(cls, paket: Path) -> 'Einrichtung'
```

#### Einrichtung.starter

```python
@property
def starter(self) -> str
```

#### Einrichtung.mcp

```python
@property
def mcp(self) -> str
```

#### Einrichtung.zeigen

```python
def zeigen(self, _rumpf: Any=None) -> Antwort
```

Was eingerichtet ist, je Eintrag in einem Satz ([[opencivil.programm.einrichtung#Einrichtung.stand|stand]]).

#### Einrichtung.aendern

```python
def aendern(self, rumpf: Any) -> Antwort
```

Traegt ein oder aus – `{"menue": true}`, `{"claude": false}` –
oder haelt fest, dass die Seite beim Start gefragt und gezeigt hat,
was nachgezogen ist (`{"gezeigt": true}`). Die Antwort ist der neue
Stand, dazu in `meldung`, was geschehen ist.

#### Einrichtung.stand

```python
def stand(self) -> Dict[str, Any]
```

Wo das Paket liegt, ob die Seite schon gefragt hat, wie jeder Eintrag
steht ([[opencivil.programm.einrichtung#_stand|_stand]]), die Zeile fuer Claude Code und was beim Start
nachgezogen ist.

#### Einrichtung.nachziehen

```python
def nachziehen(self) -> List[str]
```

Zieht die Eintraege eines umgezogenen Pakets hierher nach (Dateikopf,
«Umgezogen»). Gibt in Saetzen zurueck, was es nachgezogen hat, und
haelt sie fuer die Seite fest ([[opencivil.programm.einrichtung#Einrichtung|nachgezogen]]).

#### Einrichtung._gemerkt

```python
def _gemerkt(self) -> Dict[str, Any]
```

Was sich das Programm gemerkt hat – leer, wo nichts oder nichts Lesbares dasteht.

#### Einrichtung._gezeigt

```python
def _gezeigt(self, gezeigt: bool) -> str
```

Ob die Seite beim Start gefragt hat – dann fragt sie nicht wieder, und das Nachgezogene ist gesagt.

#### Einrichtung._menue_ziel

```python
def _menue_ziel(self) -> Optional[str]
```

Der Starter, auf den der Eintrag im Menue zeigt – `None` ohne Eintrag.

#### Einrichtung._claude_lesen

```python
def _claude_lesen(self) -> Tuple[Optional[bytes], Dict[str, Any]]
```

Die Einstellungen von Claude Desktop, wie sie dastehen und gelesen –
`(None, {})`, wo es die Datei noch nicht gibt. Wo das Programm sie
nicht aendern darf, sagt es ein [[opencivil.projekt.datei#DateiFehler|DateiFehler]].

#### Einrichtung._claude_schreiben

```python
def _claude_schreiben(self, roh: Optional[bytes], einstellungen: Dict[str, Any]) -> Optional[Path]
```

Schreibt die Einstellungen von Claude, die alte Datei vorher daneben – gibt die Sicherung zurueck.

### _stand

```python
def _stand(an: bool, satz: str, *, geht: bool=True, falsch: bool=False) -> Dict[str, Any]
```

Wie ein Eintrag steht: ob er auf dieses Programm zeigt, ob er sich
umschalten laesst, ein Satz dazu, und ob der Satz sagt, dass etwas falsch
ist – dann zeigt ihn die Seite rot.

### _verwaist

```python
def _verwaist(ziel: str, name: str) -> bool
```

Ob `ziel` der Starter `name` eines Pakets ist, das es dort nicht mehr gibt.

### _befehl

```python
def _befehl(zugang: Any) -> Optional[str]
```

Das Programm, das ein Zugang startet – `None`, wo keines dasteht.

### _zeile

```python
def _zeile(zugang: Any) -> str
```

Ein Zugang, wie er in einem Terminal stuende: das Programm mit seinen Argumenten.

### _desktop

```python
def _desktop(paket: Path) -> str
```

Der Eintrag im Menue fuer das Paket in `paket`, nach der Desktop Entry
Specification 1.5. Aus dem Menue startet das Programm ohne Terminal: was
es meldet, kommt darum in sein Protokoll (`--protokoll`). Mit
`TryExec` blendet das Menue den Eintrag aus, sobald der Starter nicht
mehr dort liegt.

### _desktop_wert

```python
def _desktop_wert(text: str) -> str
```

Ein Wert der Art «string»: Rueckstrich, Zeilenwechsel und Tabulator mit Escape.

### _desktop_lesen

```python
def _desktop_lesen(wert: str) -> str
```

Ein Wert der Art «string», wie er war ([[opencivil.programm.einrichtung#_desktop_wert|_desktop_wert]]).

### _desktop_befehl

```python
def _desktop_befehl(pfad: Path) -> str
```

Ein Programm fuer «Exec»: in Anfuehrungszeichen, darin «"», «`», «\$» und
der Rueckstrich mit einem Rueckstrich davor, darueber die Escapes von
[[opencivil.programm.einrichtung#_desktop_wert|_desktop_wert]], und «%» doppelt. Ein Pfad mit Leerzeichen,
Anfuehrungszeichen oder Prozent startet so, wie er ist.


## Konstanten

- `STARTER = 'OpenCivil'` – Die beiden Starter des Pakets und der Ordner des Programms daneben – so legt `werkzeug/paket.py` sie an.
- `MCP_STARTER = 'opencivil-mcp'`
- `PROGRAMM = 'programm'`
- `MENUEDATEI = 'io.github.graphoflife.OpenCivilToolkitSIA.desktop'` – Die Datei des Eintrags im Menue, unter `$XDG_DATA_HOME/applications`: mit der Adresse des Repos davor, wie die Desktop Entry Specification es empfiehlt – so heisst keine andere.
- `ZUGANG = SERVER['name']` – Wie der Zugang in den Einstellungen von Claude heisst: wie er sich selbst.
- `VORHER = 'vor OpenCivil'` – Was in der Klammer steht, wenn die Einstellungen von Claude beiseitegelegt werden.
- `NEU_STARTEN = 'Claude Desktop ganz beenden und neu starten, damit es gilt.'` – Was ein Eintrag bei Claude braucht, damit es gilt.

## Braucht

- [[opencivil.mcp.server]]
- [[opencivil.programm]]
- [[opencivil.programm.pfade]]
- [[opencivil.projekt.datei]]
- [[opencivil.web.dienst]]
- [[opencivil.web.umschlag]]

## Gebraucht von

- [[opencivil.programm.starter]]
