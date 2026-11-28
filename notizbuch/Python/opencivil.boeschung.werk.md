---
erzeugt: 7f327885a808
art: modul
tags: [modul]
---
> [!abstract] opencivil/boeschung/werk.py
> eine Böschung im Rechenwerk.
> Paket [[opencivil.boeschung]] · [Quelltext](../../opencivil/boeschung/werk.py)

## VERANTWORTUNG

Was eine Böschung im Rechenwerk anmeldet: eine Prozedur, die ihre
Zeichnung prüft ([[opencivil.boeschung.pruefen|pruefen]]) und die Herleitung
schreibt ([[opencivil.boeschung.herleitung|herleitung]]).


## DAS ERGEBNIS

kommt als Befund in die Lösung ([[opencivil.boeschung.werk#Boeschungsbefund|Boeschungsbefund]]); Zeichnung und
Zusammenfassung lesen es dort. Eine Böschung, der etwas fehlt, ist ein
Befund mit Meldung und keine Ausnahme: der Rest des Projekts rechnet weiter.


## NOCH OHNE GLEITKREISE

Gleitkreise und Nachweise kommen in den nächsten Schritten (Plan vom
2026-11-27, Schritt 15 b–g). Bis dahin rechnet die Böschung ihre Form.

## Inhalt

### Boeschungsbefund

```python
@dataclass
class Boeschungsbefund
```

Was die Rechnung fand: die Böschung und ihre Meldungen.

- `boeschung: Boeschung`
- `meldungen: List[Meldung]` – Was an der Zeichnung und am Boden falsch ist oder fehlt – die der Beschreibung zuerst.
- `gezeichnet: bool = False` – Ob sich ihre Linien lesen lassen: keine Meldung zur Zeichnung hält sie auf.

#### Boeschungsbefund.bereit

```python
@property
def bereit(self) -> bool
```

Ob die Böschung rechnet: keine Meldung hält sie auf.

### BoeschungsProzedur

```python
class BoeschungsProzedur(Prozedur)
```

Die ganze Böschung, geprüft und aufgeschrieben.

#### BoeschungsProzedur.rechne

```python
def rechne(self, e: Eingaben, p: Protokoll) -> Ausfuehrung
```

### Boeschungsobjekt

```python
class Boeschungsobjekt(Rechenobjekt)
```

Eine Böschung, fertig für das Rechenwerk.

- `WAS = 'Böschung'`

#### Boeschungsobjekt.abschnitt

```python
def abschnitt(self) -> Abschnitt
```

#### Boeschungsobjekt.ziele

```python
def ziele(self) -> List[str]
```

Was ein Lauf rechnen muss: die Böschung.

#### Boeschungsobjekt.rechnen_und_schreiben

```python
def rechnen_und_schreiben(self, e: Eingaben, p: Protokoll) -> Ausfuehrung
```

Die Böschung geprüft, die Herleitung geschrieben. Stimmt schon ihre
Beschreibung nicht – ein Verweis ins Leere, eine doppelte Kennung –,
sagt sie nur das: eine halb gebaute Zeichnung zu prüfen, führte in die
Irre, etwa mit «noch keine Schicht», wo eine gezeichnet ist.


## Konstanten

- `THEMA = 'Böschung'` – Unter welchem Thema ihre Herleitung in der Formelsammlung steht.

## Braucht

- [[opencivil.boeschung.herleitung]]
- [[opencivil.boeschung.modell]]
- [[opencivil.boeschung.pruefen]]
- [[opencivil.core.berechnung]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.rechenobjekt]]
- [[opencivil.stabwerk.system]]

## Gebraucht von

- [[opencivil.boeschung.herleitung]]
- [[opencivil.projekt.aufbau.boeschung]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.web.boeschungsdaten]]
