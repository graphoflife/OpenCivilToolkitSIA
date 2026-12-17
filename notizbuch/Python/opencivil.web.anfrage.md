---
erzeugt: efc928239641
art: modul
tags: [modul]
---
> [!abstract] opencivil/web/anfrage.py
> Was eine Anfrage an den Rechendienst nimmt.
> Paket [[opencivil.web]] · [Quelltext](../../opencivil/web/anfrage.py)

## VERANTWORTUNG

Eine Anfrage ist eine Funktion mit Unterschrift ([[opencivil.web.anfrage#Anfrage|Anfrage]]): ihre
Parameter sind die Felder des Rumpfs, ihre Typen sagen, was darin stehen
darf – eine [[opencivil.core.wahl#Wahl|Wahl]] eine ihrer Stellungen –,
und ein Parameter ohne Vorgabe muss kommen. So auch eine Tat in den
Einstellungen des Programms ([[opencivil.programm.einstellungen]]).
Gelesen wird der Rumpf einmal, hier. Fehlt ein Feld, kennt die Anfrage eines nicht oder hat eines
die falsche Art, ist die Anfrage falsch: der Dienst antwortet mit 400 und
sagt, was nicht passt.


## WARUM

Bis 2026-12-10 las jede Anfrage ihren Rumpf selbst, mit ``rumpf.get(...) or
...``. Ohne «projekt» rechnete der Dienst still ein leeres Projekt und
antwortete mit 200; eine Kennung `null` wurde zum leeren Text, eine Stelle
"1.5" zur Zahl.

`null` gilt als nicht gesandt: JSON kennt kein «undefined», und die Seite
schickt etwa den Zustand einer Suche, die noch nicht begonnen hat, als
`null`.

Die Sprache der Antwort steht nie im Rumpf: wer fragt, nennt sie neben ihm
([[opencivil.web.dienst#bearbeite|opencivil.web.dienst.bearbeite]]), und eine Anfrage, die sie braucht,
bekommt sie als Parameter vom Typ [[opencivil.web.anfrage#Konstanten|Sprache]].

## Inhalt

### DienstFehler

```python
class DienstFehler(Exception)
```

Fehler mit vorgegebenem Status, etwa fuer eine unbekannte Anfrage.
`daten` traegt die Antwort neben der Meldung, wo die Seite mehr wissen
muss als den Satz: welche Ziele ein Teillauf nicht kennt (`unbekannt`).

### Art

```python
@dataclass(frozen=True)
class Art
```

Was in einem Feld stehen darf – `wort` nennt es in der Meldung.

- `wort: str`
- `passt: Callable[[Any], bool]`
- `lesen: Callable[[Any], Any] = lambda wert: wert`

### _art

```python
def _art(typ: Any) -> Art
```

Die [[opencivil.web.anfrage#Art|Art]] eines Typs aus der Unterschrift – `Optional` sagt nichts Neues.

### Feld

```python
@dataclass(frozen=True)
class Feld
```

Ein Feld des Rumpfs: ein Parameter der Anfrage.

- `name: str`
- `art: Art`
- `noetig: bool`

### Anfrage

```python
@dataclass(frozen=True)
class Anfrage
```

Eine Anfrage des Dienstes. Aufgerufen mit einem Rumpf liest sie ihn
([[opencivil.web.anfrage#Anfrage.lesen|lesen]]) und ruft ihre Funktion mit den Feldern – so auch, wer
den Dienst aus Python fragt.

- `name: str`
- `funktion: Callable[..., Dict[str, Any]]`
- `felder: Tuple[Feld, ...]`
- `sprachfelder: Tuple[str, ...] = ()` – Die Parameter vom Typ [[opencivil.web.anfrage#Konstanten|Sprache]] – sie stehen nicht im Rumpf.

#### Anfrage.aus

```python
@classmethod
def aus(cls, funktion: Callable[..., Dict[str, Any]]) -> 'Anfrage'
```

#### Anfrage.lesen

```python
def lesen(self, rumpf: Mapping[str, Any]) -> Dict[str, Any]
```

Die Felder des Rumpfs, gelesen – was fehlt, bekommt die Vorgabe der Funktion.

### _kurz

```python
def _kurz(wert: Any) -> str
```

Ein Wert, wie er im Rumpf stand – gekuerzt, falls es ein ganzes Projekt ist.


## Konstanten

- `Sprache = typing.NewType('Sprache', str)` – Die Sprache der Antwort, als Parameter einer Anfrage: kein Feld des Rumpfs, der Dienst gibt ihn selbst ([[opencivil.web.anfrage#Anfrage|Anfrage.__call__]]). Ein Feld «sprache» im Rumpf kennt darum keine Anfrage.
- `GenaueZahl = typing.NewType('GenaueZahl', object)` – Eine Zahl, die das Balkensystem analytisch genau liest: eine Zahl oder ein Text wie «1/3» ([[opencivil.algebra.text#bruch|bruch]]). Gelesen wird sie erst dort, wo klar ist, ob das System mit Zahlen oder genau rechnet.
- `ARTEN = {str: Art(T('ein Text'), lambda w: isinstance(w, str)), int: Art(T('e…` – Je Typ einer Unterschrift, was im Feld stehen darf und wie es gelesen wird. Ein anderer Typ ist ein Fehler im Code, schon beim Laden des Dienstes.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.projekt]]

## Gebraucht von

- [[opencivil.programm.einstellungen]]
- [[opencivil.web.dienst]]
