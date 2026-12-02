---
erzeugt: 55e67c5f66c9
art: modul
tags: [modul]
---
> [!abstract] opencivil/boeschung/herleitung.py
> wie eine Böschung ihre Rechnung aufschreibt.
> Paket [[opencivil.boeschung]] · [Quelltext](../../opencivil/boeschung/herleitung.py)

## VERANTWORTUNG

Die Böschung in Zahlen: was das Werkzeug annimmt, ihre Schichten mit ihrem
Boden ([[opencivil.boeschung.herleitung#schichttabelle|schichttabelle]]), ihr Grundwasser, ihre Gleitkreise und
Gleitpolygone von Hand, die ausgeschlossenen Kreise, die Suchraster, die
Lasten, Wände und Anker –
zuletzt die Meldungen: rot, was falsch ist, sonst als Hinweis; die Hinweise
an einem Raster erst bei seinem Nachweis. Dazu, was im Bericht über ihrer
Nachweistabelle steht ([[opencivil.boeschung.herleitung#angaben|angaben]], [[opencivil.boeschung.herleitung#gleittabelle|gleittabelle]]). Die Lamellen
je Gleitkörper und die Suchen je Raster schreibt der Nachweis
([[opencivil.boeschung.nachweis|nachweis]]).


## EINHEITEN

Orte in m, Raumlasten in kN/m³, Kohäsion, Scherfestigkeit und Lasten in
kPa, der Reibungswinkel in Grad, Kräfte eines Ankers in kN, einer Wand in
kN/m – wie in der Maske.

## Inhalt

### schreiben

```python
def schreiben(p: Protokoll, befund: 'Boeschungsbefund') -> None
```

Die ganze Herleitung – nichts davon geht in den Befund ein, also still gar keine.

### _teile

```python
def _teile(p: Protokoll, b: Boeschung) -> None
```

Die Lasten, Wände und Anker als Tabellen – je nur, wo es sie gibt.

### _wandzeile

```python
def _wandzeile(w: Wand) -> List[Zelle]
```

Eine Wand in der Tabelle: wo sie steht, wie ihr Widerstand zählt – «–», wo er einen Wert nicht liest.

### _rasterzeile

```python
def _rasterzeile(r: Suchraster) -> List[Zelle]
```

Ein Suchraster in der Tabelle: wo es liegt, seine Mittelpunkte und Radien.

### punkte

```python
def punkte(punkte: tuple) -> str
```

Die Punkte eines Polygonzugs: «(0.00; 4.00), (3.00; 1.20) und (9.00; 6.00)», in m – «keine» ohne.

### ort

```python
def ort(x: float) -> str
```

Eine Koordinate in m im Text, mit echtem Minus: «−0.02».

### _von_bis

```python
def _von_bis(von: float, bis: float) -> Zelle
```

«0.00 … 10.00» – eine Zahl, wo beide gleich sind.

### schichttabelle

```python
def schichttabelle(b: Boeschung) -> tuple
```

Kopf und Zeilen der Schichten: je Schicht ihr Verhalten, die Werte ihres
Bodens – «–», wo ihr Verhalten einen Wert nicht liest – und wie hoch
ihre Oberkante liegt.

### _hoehen

```python
def _hoehen(linie: Linie) -> Zelle
```

Wie hoch eine Linie liegt: von ihrem tiefsten bis zu ihrem höchsten Punkt, in m.

### _grundwasser

```python
def _grundwasser(spiegel: tuple) -> str
```

Ob und wo das Grundwasser steht, als Satz.

### angaben

```python
def angaben(befund: 'Boeschungsbefund') -> GleichungBlock
```

Was im Bericht über der Tabelle steht: die Verfahren und die Faktoren des Nachweises.

### gleittabelle

```python
def gleittabelle(befund: 'Boeschungsbefund') -> Optional[TabellenBlock]
```

Je Gleitkreis und Gleitpolygon von Hand, je Kreis, den ein Suchraster
fand, und je Gleitpolygon seiner Polygonsuche: wo der Kreis liegt, das
Verfahren und F – mit Bemessungswerten, beim Kreis auch nach dem
anderen Verfahren, mit charakteristischen Werten zur Auskunft. «–», wo
einer keinen Gleitkörper hat. None, solange die Böschung nicht rechnet.

### _kreisort

```python
def _kreisort(k: Optional['Gleitergebnis']) -> List[str]
```

Mittelpunkt und Radius eines Kreises – «–» beim Polygon und wo nichts gefunden ist.

### _sicherheiten

```python
def _sicherheiten(k: Optional['Gleitergebnis']) -> List[str]
```

Verfahren und die drei F eines Gleitkörpers – «–», wo es sie nicht gibt.

### _f

```python
def _f(F: float) -> str
```

F auf zwei Stellen – ∞, wo nichts treibt.


## Konstanten

- `ANNAHME = 'Eine Böschung im Schnitt, eben gerechnet: je Meter quer zum Schnitt.…` – Was das Werkzeug annimmt, in eigenen Worten.
- `SPALTEN = (('gamma', '\\gamma\\ [\\mathrm{kN/m^3}]', 1), ('gamma_g', '\\gamma_g…` – Die Spalten der Bodenwerte: Feld, Kopf der Tabelle, Stellen.

## Braucht

- [[opencivil.boeschung.modell]]
- [[opencivil.boeschung.verfahren]]
- [[opencivil.boeschung.werk]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]

## Gebraucht von

- [[opencivil.bericht.zusammenfassung]]
- [[opencivil.boeschung.nachweis]]
- [[opencivil.boeschung.pruefen]]
- [[opencivil.boeschung.werk]]
