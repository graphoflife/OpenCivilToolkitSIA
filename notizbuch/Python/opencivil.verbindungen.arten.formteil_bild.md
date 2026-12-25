---
erzeugt: afd84dae8e48
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/formteil_bild.py
> Formteile zwischen zwei Hölzern.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/formteil_bild.py)

## VERANTWORTUNG

Aus der Form eines Balkenschuhs oder der Winkel zwischen zwei Hölzern das Bild
in den Wörtern von [[opencivil.verbindungen.zeichnung]]: die Ansicht, das
tragende Holz im Schnitt, und der Blick quer dazu. Das Teil ist nur angedeutet: seine
Blechdicke und die genaue Lage der Nägel stehen im Datenblatt. Gerechnet wird
hier nichts.


## ACHSEN

In mm. Null ist die Fuge: am Schuh auf der Höhe der Unterkante des
Nebenträgers, an den Winkeln in der Mitte des oberen Holzes.

## Inhalt

### reihen

```python
def reihen(von: float, bis: float) -> List[float]
```

Nagelreihen dazwischen, die äusserste an beiden Enden.

### winkelverbinder

```python
def winkelverbinder(f: 'Winkelform') -> List[Sicht]
```

Die Ansicht des oberen Holzes, das untere im Schnitt, und darunter umgekehrt.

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
- [[opencivil.verbindungen.arten.winkelverbinder]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.balkenschuh]]
- [[opencivil.verbindungen.arten.winkelverbinder]]
