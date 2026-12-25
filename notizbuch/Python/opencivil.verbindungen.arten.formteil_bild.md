---
erzeugt: 3a21d1f4a32f
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/formteil_bild.py
> Formteile zwischen zwei Hölzern.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/formteil_bild.py)

## VERANTWORTUNG

Aus der Form eines Balkenschuhs das Bild in den Wörtern von
[[opencivil.verbindungen.zeichnung]]: die Ansicht, der Hauptträger im
Schnitt, und der Blick auf die Fuge. Das Teil ist nur angedeutet: seine
Blechdicke und die genaue Lage der Nägel stehen im Datenblatt. Gerechnet wird
hier nichts.


## ACHSEN

In mm. Null ist die Fuge auf der Höhe der Unterkante des Nebenträgers.

## Inhalt

### reihen

```python
def reihen(von: float, bis: float) -> List[float]
```

Nagelreihen dazwischen, die äusserste an beiden Enden.

### balkenschuh

```python
def balkenschuh(f: 'Form') -> List[Sicht]
```

Die Ansicht und darunter die Fuge.


## Konstanten

- `UEBERSTAND = 80.0` – So weit ist ein Holz neben dem Teil weitergezeichnet, mm.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.verbindungen.arten.balkenschuh]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.balkenschuh]]
