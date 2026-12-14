---
erzeugt: ee4018923e74
art: modul
tags: [modul]
---
> [!abstract] opencivil/querschnitt/zeichnung.py
> die Zeichnung einer Querschnittsanalyse, geprueft.
> Paket [[opencivil.querschnitt]] · [Quelltext](../../opencivil/querschnitt/zeichnung.py)

## VERANTWORTUNG

Ob eine Zeichnung stimmt, in mm und ohne Rechenwerk ([[opencivil.querschnitt.zeichnung#Zeichnung|Zeichnung]]),
und was nicht stimmt, je Element ([[opencivil.querschnitt.zeichnung#Meldung|Meldung]]). Kreuzt sich ein
Polygon, ueberlappen sich zwei, liegt ein Stab nicht ganz im Beton oder eine
Wand ausserhalb – dann sagt es eine Meldung mit dem Element, das nicht
stimmt. Das Zeichenfenster zeigt alle ([[opencivil.web.zeichengeometrie]]);
das Bauteil ([[opencivil.querschnitt.analyse#Querschnittsanalyse|Querschnittsanalyse]])
rechnet nur mit einer Zeichnung ohne Meldung und nennt sonst die erste,
als [[opencivil.querschnitt.geometrie#GeometrieFehler|GeometrieFehler]].

Geprueft wird erst hier und nicht beim Oeffnen der Datei: eine Analyse mit
einem verunglueckten Polygon soll sich oeffnen und korrigieren lassen. Bis
2026-12-11 stand die Zeichnung in analyse.py, mit dem Bauteil und seinen
Herleitungen.

## Inhalt

### Meldung

```python
@dataclass(frozen=True)
class Meldung
```

Was an der Zeichnung nicht stimmt, und welche Elemente es betrifft. Der
Text nennt sie beim Namen, `elemente` traegt ihre Kennungen.

- `text: str`
- `elemente: Tuple[str, ...]`
- `fehler: bool = True` – Ob etwas nicht stimmt – sonst fehlt nur etwas, und die Zeichnung ist unfertig: «Es gibt kein Polygon mit Material» bei Bewehrung allein.

### Zeichnung

```python
class Zeichnung
```

Die Zeichnung einer Analyse, geprueft – in mm und ohne Rechenwerk.

Sammelt jede Meldung, statt bei der ersten abzubrechen: das Zeichenfenster
zeigt sie alle auf einmal, jede an ihrem Element. Das Bauteil
([[opencivil.querschnitt.analyse#Querschnittsanalyse|Querschnittsanalyse]]) baut darauf
und bricht bei der ersten ab – gerechnet wird nur, was ganz stimmt.
Dieselben Pruefungen an einer Stelle.

Jedes Element ist ein Woerterbuch mit `name` und `kennung`, wie sie
[[opencivil.projekt.qa_elemente#elemente|elemente]] vergibt – benannt wird hier
nichts. `polygone` tragen `punkte`, `traegt` (ohne Material ist
es eine Aussparung), `beton`: ob Bewehrung in ihm liegen darf
([[opencivil.querschnitt.bauweise#Konstanten|BEWEHRT]]), und `profil`: beim
Umriss eines Stahlprofils seine Lage, sonst `None` – ein Polygon mit
Material darin ersetzte seinen Stahl und ist ein Fehler, im Loch eines
Rohrs dagegen fuellt es das Rohr. `staebe` `lage`
und `durchmesser`, `linien` und `waende` die Felder der
Beschreibung, `spannglieder` wie die Staebe, mit dem Durchmesser ihrer
Flaeche.

#### Zeichnung.gueltig

```python
@property
def gueltig(self) -> bool
```

#### Zeichnung.gewicht

```python
def gewicht(self, i: int) -> float
```

+1 fuer ein Polygon mit Material, -1 fuer eine Aussparung darin, sonst 0.

#### Zeichnung.innerstes

```python
def innerstes(self, p: Punkt) -> Optional[int]
```

#### Zeichnung._linie

```python
def _linie(self, l: Mapping) -> Optional[geo.Stablinie]
```

Die aufgeloeste Linie – auch wenn ein Stab danebenliegt, fuer die Zeichnung.

#### Zeichnung._zellen

```python
def _zellen(self, waende: Sequence[Mapping]) -> List[Tuple[List[Punkt], float]]
```

Die geschlossenen Flaechen der Wandachsen, als Umriss und Flaeche, in mm.

Gesucht wird in Metern, wie im Nachweis: die Toleranz, ab der zwei
Wandenden ein Knoten sind, ist eine Laenge. In Millimetern gesucht,
hiesse sie hier etwas anderes als dort – und das Fenster zeigte eine
Zelle nicht, mit der gerechnet wird.


## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.querschnitt.geometrie]]
- [[opencivil.querschnitt.schubwaende]]

## Gebraucht von

- [[opencivil.querschnitt.analyse]]
- [[opencivil.web.zeichengeometrie]]
