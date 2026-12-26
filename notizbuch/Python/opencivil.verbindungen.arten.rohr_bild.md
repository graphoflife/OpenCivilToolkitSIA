---
erzeugt: cffa3cf9ac04
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/rohr_bild.py
> Ansicht und Schnitt eines geschlitzten Rohrs am Knotenblech.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/rohr_bild.py)

## VERANTWORTUNG

Aus der [[opencivil.verbindungen.arten.rohr#Form|Form]] das Bild in den Wörtern von
[[opencivil.verbindungen.zeichnung]]: oben die Ansicht auf das Blech, das Rohr
darüber geschoben; darunter der Schnitt längs, von oben. Gerechnet wird hier nichts.


## IM RAUM

Das Rohr sind zwei Hälften, links und rechts des Blechs. So weit der Schlitz geht,
liegen sie auseinander, dahinter aneinander.

## Inhalt

### bild

```python
def bild(f: 'Form') -> List[Sicht]
```

Die Ansicht und darunter der Schnitt.

### _haelfte

```python
def _haelfte(f: 'Form', neben: float) -> List[Punkt]
```

Die Rohrhälfte auf der Seite y > 0, ab `neben` der Mitte, als Fläche quer
zum Stab: aussen von oben nach unten, innen zurück. In mm.

### raum

```python
def raum(f: 'Form') -> Raumbild
```


## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.verbindungen.arten.blechform_bild]]
- [[opencivil.verbindungen.arten.fahnenblech_bild]]
- [[opencivil.verbindungen.arten.rohr]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.rohr]]
