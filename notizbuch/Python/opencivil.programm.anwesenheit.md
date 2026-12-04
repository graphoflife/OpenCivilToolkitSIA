---
erzeugt: c53720896569
art: modul
tags: [modul]
---
> [!abstract] opencivil/programm/anwesenheit.py
> ob noch ein Fenster offen ist.
> Paket [[opencivil.programm]] · [Quelltext](../../opencivil/programm/anwesenheit.py)

## VERANTWORTUNG

Das Programm beendet sich, wenn kein Fenster mehr offen ist. Ob eines offen
ist, weiss nur die Seite darin: sie meldet sich, solange sie offen ist, alle
halbe Minute (`web/js/programm.js`), und meldet sich ab, wenn sie geht.
[[opencivil.programm.anwesenheit#Anwesenheit|Anwesenheit]] fuehrt darueber Buch.


## DREI FRISTEN

- Nach dem Start, und wann immer ein neues Fenster aufgeht, wartet das
  Programm bis zu [[opencivil.programm.anwesenheit#Konstanten|WARTEN_S]] auf eine neue Seite: ein Browser, der
  erst startet, braucht seine Zeit.
- Hat sich die letzte Seite abgemeldet, bleibt es noch [[opencivil.programm.anwesenheit#Konstanten|NACHLAUF_S]]:
  wer die Seite neu laedt, meldet sie ab und gleich wieder an.
- Eine Seite, die sich [[opencivil.programm.anwesenheit#Konstanten|STILLE_S]] lang nicht meldet, gilt als zu –
  etwa nach einem Absturz, der keine Abmeldung mehr schickte. Fuenf Minuten,
  weil Browser die Uhr einer Seite im Hintergrund bis auf einmal je Minute
  drosseln.

Gemessen wird mit `time.monotonic`: unter Linux und macOS steht diese Uhr
still, solange der Rechner schlaeft – nach dem Aufwachen gilt keine Seite
als zu, nur weil sie geschlafen hat.


## ZU IST ZU

Hat [[opencivil.programm.anwesenheit#Anwesenheit.verlassen|Anwesenheit.verlassen]] einmal ja gesagt, nimmt sie keine Seite
und kein Fenster mehr an. So endet das Programm nie, waehrend ein zweiter
Start gerade ein Fenster bei ihm bestellt hat: der bekommt ein Nein und
startet nach ihm ein neues.

## Inhalt

### Anwesenheit

```python
class Anwesenheit
```

Welche Seiten offen sind – und ob das Programm noch gebraucht wird ([[opencivil.programm.anwesenheit#Anwesenheit.verlassen|verlassen]]).

#### Anwesenheit.hier

```python
def hier(self, seite: str) -> bool
```

Die Seite `seite` ist offen – False, wenn das Programm schon endet.
Ist sie neu, ist sie die erwartete: die Frist fuer sie ist um.

#### Anwesenheit.weg

```python
def weg(self, seite: str) -> None
```

Die Seite `seite` geht. War sie die letzte, bleibt das Programm noch den Nachlauf lang.

#### Anwesenheit.abtreten

```python
def abtreten(self) -> bool
```

Ein anderes Programm will laufen: ist keine Seite offen, endet dieses
jetzt, auch in einer Frist – True. Sonst bleibt es, und die Seiten
darin auch.

#### Anwesenheit.erwarten

```python
def erwarten(self) -> bool
```

Ein neues Fenster geht auf: das Programm wartet auf seine Seite – False, wenn es schon endet.

#### Anwesenheit.verlassen

```python
def verlassen(self) -> bool
```

Ob keine Seite mehr offen ist und keine Frist mehr laeuft – dann fuer immer.

#### Anwesenheit._aufraeumen

```python
def _aufraeumen(self) -> None
```

Vergisst die Seiten, die zu lange geschwiegen haben.

### seite_von

```python
def seite_von(rumpf: Any) -> Optional[str]
```

Die Kennung der Seite in einer Anfrage `{"seite": …}` – `None`, wenn
keine taugt. Jede Seite waehlt ihre selbst (`web/js/programm.js`).


## Konstanten

- `WARTEN_S = 120.0` – So lange wartet das Programm auf die Seite eines neuen Fensters, in Sekunden.
- `NACHLAUF_S = 15.0` – So lange bleibt es, nachdem sich die letzte Seite abgemeldet hat.
- `STILLE_S = 300.0` – So lange darf eine Seite schweigen, bevor sie als zu gilt.

## Gebraucht von

- [[opencivil.programm.arbeitsstand]]
- [[opencivil.programm.starter]]
