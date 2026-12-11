---
erzeugt: 3c74f56bdd9e
art: modul
tags: [modul]
---
> [!abstract] opencivil/programm/einrichtung.py
> das Programm im Menue und in Claude Desktop.
> Paket [[opencivil.programm]] · [Quelltext](../../opencivil/programm/einrichtung.py)

## VERANTWORTUNG

Was das Paket (`werkzeug/paket.py`) auf dem Rechner einrichtet, damit
man es findet: einen Eintrag im Menue der Programme – wie er je System
aussieht, sagt [[opencivil.programm.menue|menue]] – und den Zugang fuer
Claude Desktop. Beides nur auf Wunsch – beim ersten Start fragt die Seite
einmal, in den Einstellungen schaltet man um (`web/js/einrichtung.js`) –
und nur aus dem Paket: nur dort gibt es Starter, auf die ein Eintrag zeigen
kann ([[opencivil.programm.paketordner#paket|paket]]). Fuer Claude Code
nennt es die Zeile, die den Zugang eintraegt; dessen Einstellungen fasst
das Programm nicht an.

Was eingerichtet ist, steht in den Dateien selbst und nicht in einer Liste
daneben: ob das Programm im Menue steht, sagt dessen Eintrag, ob Claude es
kennt, die Einstellungen von Claude. Selbst merkt sich das Programm nur, ob
es beim ersten Start schon gefragt hat.


## DIE EINSTELLUNGEN VON CLAUDE GEHOEREN DEM BENUTZER

Das Programm aendert darin nur seinen Zugang – «opencivil» unter
«mcpServers» – und laesst alles andere stehen. Vor jeder Aenderung legt es
die Datei daneben ([[opencivil.projekt.datei#beiseitelegen|beiseitelegen]]), und die
neue behaelt ihre Rechte. Was es darin nicht lesen kann, aendert es nicht.


## DER ZUGANG JE SYSTEM

Unter Linux und macOS startet Claude den Starter `opencivil-mcp` des
Pakets. Unter Windows startet es das Python des Pakets mit seinen
Argumenten ([[opencivil.programm.paketordner#aufruf|aufruf]]): einen Starter
`.cmd` startete nicht jedes Programm ohne eine Konsole dazwischen.


## UMGEZOGEN

Liegt das Paket nicht mehr, wo es beim Einrichten lag, zeigen seine Eintraege
ins Leere: das Menue blendet seinen aus, Claude findet den Zugang nicht. Beim
Start zieht das Programm sie nach ([[opencivil.programm.einrichtung#Einrichtung.nachziehen|Einrichtung.nachziehen]]) – nur
seine eigenen, und nur, wo es ihr Paket nicht mehr gibt: ein zweites Paket,
das noch daliegt, behaelt sie.

## Inhalt

### claude_datei

```python
def claude_datei(welches: str) -> Path
```

Wo Claude Desktop auf dem System `welches` seine Einstellungen hat.
Unter Windows hat Claude aus dem Microsoft Store einen eigenen Ordner
unter `%LOCALAPPDATA%\Packages` – nach Vorgabe, nicht nachgeschlagen:
gibt es ihn, gilt er.

### zugang_fuer

```python
def zugang_fuer(paket: PurePath, welches: str) -> Dict[str, Any]
```

Wie Claude den Zugang des Pakets in `paket` startet (Dateikopf, «Der Zugang je System»).

### claude_code_zeile

```python
def claude_code_zeile(paket: PurePath, welches: str) -> str
```

Die Zeile, die den Zugang in Claude Code eintraegt – fuer alle Projekte, in einem Terminal des Systems.

### Einrichtung

```python
@dataclass
class Einrichtung
```

Was das Paket in `paket` auf dem System `welches` einrichtet, und wo:
den Eintrag im Menue (`menue`), den Zugang in den Einstellungen von
Claude Desktop (`claude`), und wo es sich merkt, ob es gefragt hat
(`einstellungen`). Die Orte des Systems gibt [[opencivil.programm.einrichtung#Einrichtung.fuer|fuer]]; ein Test
nimmt leere Ordner. Was die Seite tun kann, nennt [[opencivil.programm.einrichtung#Einrichtung.taten|taten]], je Tat
ein Weg ([[opencivil.programm.einstellungen|einstellungen]]).

- `WEG = 'einrichtung'`
- `OHNE_PAKET = 'Das Programm läuft aus dem Quellcode. Ins Menü und in Claude Desktop…` – Was die Seite sieht, wo das Programm aus dem Quellcode laeuft.
- `FEHLER = (DateiFehler,)` – Was eine Tat wirft, wenn sie nicht geht – ihr Satz geht zur Seite.
- `paket: Path`
- `menue: Menue`
- `claude: Path`
- `einstellungen: Path`
- `welches: str = system.LINUX`
- `nachgezogen: List[str] = field(default_factory=list)` – Was [[opencivil.programm.einrichtung#Einrichtung.nachziehen|nachziehen]] beim Start nachgezogen hat, bis die Seite es gezeigt hat.

#### Einrichtung.fuer

```python
@classmethod
def fuer(cls, paket: Path) -> 'Einrichtung'
```

#### Einrichtung._zugang_paket

```python
def _zugang_paket(self, zugang: Any) -> Optional[Path]
```

Das Paket, dessen Zugang `zugang` startet – `None`, wo er von keinem ist.

#### Einrichtung.taten

```python
def taten(self) -> Tuple[Callable[..., Optional[str]], ...]
```

Ins Menue und in Claude Desktop ein- oder austragen, und festhalten,
dass die Seite beim Start gefragt und gezeigt hat, was nachgezogen ist.

#### Einrichtung.stand

```python
def stand(self) -> Dict[str, Any]
```

Wo das Paket liegt, ob die Seite schon gefragt hat, wie jeder Eintrag
steht, in der Reihenfolge der Seite (`eintraege`, [[opencivil.programm.einrichtung#_stand|_stand]]),
die Zeile fuer Claude Code und was beim Start nachgezogen ist.

#### Einrichtung.nachziehen

```python
def nachziehen(self) -> List[str]
```

Zieht die Eintraege eines umgezogenen Pakets hierher nach (Dateikopf,
«Umgezogen»). Gibt in Saetzen zurueck, was es nachgezogen hat, und
haelt sie fuer die Seite fest ([[opencivil.programm.einrichtung#Einrichtung|nachgezogen]]).

#### Einrichtung.gezeigt

```python
def gezeigt(self, gezeigt: bool) -> None
```

Ob die Seite beim Start gefragt hat – dann fragt sie nicht wieder, und das Nachgezogene ist gesagt.

#### Einrichtung.ins_menue

```python
def ins_menue(self, an: bool) -> str
```

Traegt das Programm ins Menue ein oder aus.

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

#### Einrichtung.in_claude

```python
def in_claude(self, an: bool) -> str
```

Traegt den Zugang in die Einstellungen von Claude Desktop ein oder aus.

### _stand

```python
def _stand(an: bool, satz: str, *, tat: str, titel: str, wahl: str, geht: bool=True, falsch: bool=False) -> Dict[str, Any]
```

Wie ein Eintrag steht: ob er auf dieses Programm zeigt, ob er sich
umschalten laesst, ein Satz dazu, und ob der Satz sagt, dass etwas falsch
ist – dann zeigt ihn die Seite rot. Dazu, welche Tat ihn umschaltet,
wie der Schalter heisst und was er waehlt.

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


## Konstanten

- `ZUGANG = SERVER['name']` – Wie der Zugang in den Einstellungen von Claude heisst: wie er sich selbst.
- `CLAUDE_DATEI = 'claude_desktop_config.json'` – Die Einstellungen von Claude Desktop, in ihrem Ordner.
- `VORHER = 'vor OpenCivil'` – Was in der Klammer steht, wenn die Einstellungen von Claude beiseitegelegt werden.
- `NEU_STARTEN = 'Claude Desktop ganz beenden und neu starten, damit es gilt.'` – Was ein Eintrag bei Claude braucht, damit es gilt.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.mcp.server]]
- [[opencivil.programm]]
- [[opencivil.programm.menue]]
- [[opencivil.programm.merken]]
- [[opencivil.programm.paketordner]]
- [[opencivil.programm.pfade]]
- [[opencivil.programm.system]]
- [[opencivil.projekt.datei]]

## Gebraucht von

- [[opencivil.programm.starter]]
