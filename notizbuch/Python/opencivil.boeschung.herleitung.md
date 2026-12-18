---
erzeugt: 984847299671
art: modul
tags: [modul]
---
> [!abstract] opencivil/boeschung/herleitung.py
> wie eine Böschung ihre Rechnung aufschreibt.
> Paket [[opencivil.boeschung]] · [Quelltext](../../opencivil/boeschung/herleitung.py)

## VERANTWORTUNG

Die Böschung in Zahlen: was das Werkzeug annimmt, ihre Schichten mit ihrem
Boden ([[opencivil.boeschung.herleitung#schichttabelle|schichttabelle]]), ihr Grundwasser und seine rasche Absenkung,
ihre Gleitkreise und Gleitpolygone von Hand, die ausgeschlossenen Kreise,
die Suchraster, die Lasten, Wände und Anker – als unendlich lange
Böschung ihr Hang mit seinem Boden ([[opencivil.boeschung.herleitung#hangtabelle|hangtabelle]]) –, dann die
Meldungen: rot, was falsch ist, sonst als Hinweis. Was an einem Gleitkreis,
Gleitpolygon oder Raster nicht stimmt, steht erst bei seinem Nachweis, rot
wie hier, und nur dort – bis 2026-12-03 stand es zweimal, hier rot und
dort grau. Zuletzt, mit Erdbeben, woher seine
Ersatzkraft kommt ([[opencivil.boeschung.erdbeben#schreiben|schreiben]]). Dazu,
was im Bericht über ihrer Nachweistabelle steht ([[opencivil.boeschung.herleitung#angaben|angaben]],
[[opencivil.boeschung.herleitung#gleittabelle|gleittabelle]]). Die Lamellen je Gleitkörper und die Suchen je Raster
schreibt der Nachweis ([[opencivil.boeschung.nachweis|nachweis]]).


## EINHEITEN

Orte in m, Raumlasten in kN/m³, Kohäsion, Scherfestigkeit und Lasten in
kPa, der Reibungswinkel in Grad, Kräfte eines Ankers in kN, einer Wand in
kN/m – wie in der Maske.

## Inhalt

### schreiben

```python
def schreiben(p: Protokoll, befund: Befund, basis: str) -> None
```

Die ganze Herleitung – nichts davon geht in den Befund ein, also still
gar keine. `basis`: die Kennung der Böschung, unter der die
Zwischenwerte des Erdbebens stehen.

### _schnitt

```python
def _schnitt(p: Protokoll, b: Boeschung) -> None
```

Die gezeichnete Böschung: was angenommen ist, Schichten, Wasser, Gleitflächen, Raster, Lasten, Wände, Anker.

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

Kopf und Zeilen der Schichten: je Schicht ihr Boden, ihr Verhalten, die
Werte ihres Bodens – «–», wo ihr Verhalten einen Wert nicht liest – und
wie hoch ihre Oberkante liegt.

### hangtabelle

```python
def hangtabelle(h: Hang) -> tuple
```

Kopf und Zeile des Hangs: seine Neigung, die Tiefe der Gleitfläche und
des Grundwasserspiegels – «–» ohne Wasser –, sein Boden, das Verhalten
und die Werte seines Bodens wie bei einer Schicht.

### _bodenzellen

```python
def _bodenzellen(boden: Boden) -> List[Zelle]
```

Der Name eines Bodens, sein Verhalten und seine Werte – «–», wo sein
Verhalten einen Wert nicht liest.

### _hoehen

```python
def _hoehen(linie: Linie) -> Zelle
```

Wie hoch eine Linie liegt: von ihrem tiefsten bis zu ihrem höchsten Punkt, in m.

### _grundwasser

```python
def _grundwasser(b: Boeschung) -> str
```

Ob und wo das Grundwasser steht, als Satz – mit der raschen Absenkung, wo sie gezeichnet ist.

### _spiegel

```python
def _spiegel(w: Linie) -> str
```

Ein Spiegel mit Namen und Höhe: «GW1, auf y = 4.00 m».

### angaben

```python
def angaben(befund: Befund) -> GleichungBlock
```

Was im Bericht über der Tabelle steht: die Verfahren – oder, dass es
eine unendlich lange Böschung ist – und die Faktoren des Nachweises,
mit Erdbeben dazu k_h und, wo es veränderliche Lasten gibt, ψ_2.

### gleittabelle

```python
def gleittabelle(befund: Befund) -> Optional[TabellenBlock]
```

Je Gleitkreis und Gleitpolygon von Hand, je Kreis, den ein Suchraster
fand, und je Gleitpolygon seiner Polygonsuche: wo der Kreis liegt, das
Verfahren und F – mit Bemessungswerten, beim Kreis auch nach dem
anderen Verfahren, mit charakteristischen Werten zur Auskunft. «–», wo
einer keinen Gleitkörper hat. Der Hang hat eine Zeile mit seiner
Neigung und Tiefe. None, solange die Böschung nicht rechnet.

### _hangzeile

```python
def _hangzeile(befund: Hangbefund) -> Optional[TabellenBlock]
```

Der Hang in der Tabelle: Neigung, Tiefen, F mit Bemessungswerten und
charakteristisch – None, solange er nicht rechnet.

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

- `Befund = Union['Boeschungsbefund', Hangbefund]` – Ein Befund der Böschung: der gezeichneten oder der unendlich langen.
- `ANNAHME = T('Eine Böschung im Schnitt, eben gerechnet: je Meter quer zum Schnit…` – Was das Werkzeug annimmt, in eigenen Worten.
- `SPALTEN = (('gamma', '\\gamma\\ [\\mathrm{kN/m^3}]', 1), ('gamma_g', '\\gamma_g…` – Die Spalten der Bodenwerte: Feld, Kopf der Tabelle, Stellen.
- `ABSENKUNG = T('Das freie Wasser sinkt bis dorthin, das Wasser im Boden folgt nich…` – Was nach einer raschen Absenkung im Boden gilt, in eigenen Worten – nach Vorgabe, nicht nachgeschlagen.

## Braucht

- [[opencivil.boeschung.erdbeben]]
- [[opencivil.boeschung.modell]]
- [[opencivil.boeschung.unendlich]]
- [[opencivil.boeschung.verfahren]]
- [[opencivil.boeschung.werk]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]

## Gebraucht von

- [[opencivil.bericht.zusammenfassung]]
- [[opencivil.boeschung.nachweis]]
- [[opencivil.boeschung.pruefen]]
- [[opencivil.boeschung.werk]]
