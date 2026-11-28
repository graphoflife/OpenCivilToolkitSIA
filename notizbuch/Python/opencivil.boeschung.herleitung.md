---
erzeugt: 0cbc4a06c85a
art: modul
tags: [modul]
---
> [!abstract] opencivil/boeschung/herleitung.py
> wie eine Böschung ihre Rechnung aufschreibt.
> Paket [[opencivil.boeschung]] · [Quelltext](../../opencivil/boeschung/herleitung.py)

## VERANTWORTUNG

Die Böschung in Zahlen: was das Werkzeug annimmt, ihre Schichten mit ihrem
Boden ([[opencivil.boeschung.herleitung#schichttabelle|schichttabelle]]), ihr Grundwasser, ihre Gleitkreise von Hand
– zuletzt die Meldungen: rot, was falsch ist, sonst als Hinweis. Dazu, was
im Bericht über ihrer Nachweistabelle steht ([[opencivil.boeschung.herleitung#angaben|angaben]],
[[opencivil.boeschung.herleitung#kreistabelle|kreistabelle]]). Die Lamellen je Kreis schreibt der Nachweis
([[opencivil.boeschung.nachweis|nachweis]]).


## EINHEITEN

Orte in m, Raumlasten in kN/m³, Kohäsion und Scherfestigkeit in kPa, der
Reibungswinkel in Grad – wie in der Maske.

## Inhalt

### schreiben

```python
def schreiben(p: Protokoll, befund: 'Boeschungsbefund') -> None
```

Die ganze Herleitung – nichts davon geht in den Befund ein, also still gar keine.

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

Was im Bericht über der Tabelle steht: das Verfahren und die Faktoren des Nachweises.

### kreistabelle

```python
def kreistabelle(befund: 'Boeschungsbefund') -> Optional[TabellenBlock]
```

Je Gleitkreis von Hand sein Mittelpunkt, sein Radius und F: nach dem
gewählten Verfahren und dem anderen mit Bemessungswerten, mit
charakteristischen Werten zur Auskunft – «–», wo er keinen Gleitkörper
schneidet. None, solange die Böschung nicht rechnet.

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
- [[opencivil.boeschung.werk]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]

## Gebraucht von

- [[opencivil.bericht.zusammenfassung]]
- [[opencivil.boeschung.werk]]
