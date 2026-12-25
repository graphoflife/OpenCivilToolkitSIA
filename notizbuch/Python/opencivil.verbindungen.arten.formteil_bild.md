---
erzeugt: 9cbe59cb86da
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

### _winkel

```python
def _winkel(f: 'Winkelform') -> Tuple[float, float, List[float]]
```

Wie weit die Schenkel eines Winkels reichen, seine halbe Breite und die Höhe der Nagelreihen, mm.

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

### winkel_im_raum

```python
def winkel_im_raum(f: 'Winkelform') -> Raumbild
```

### schuh_im_raum

```python
def schuh_im_raum(f: 'Form') -> Raumbild
```


## Konstanten

- `NAGELLAENGE = 40.0` – So lang sind die Nägel eines Schuhs im räumlichen Bild, mm.
- `UEBERSTAND = 80.0` – So weit ist ein Holz neben dem Teil weitergezeichnet, mm.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.verbindungen.arten.balkenschuh]]
- [[opencivil.verbindungen.arten.winkelverbinder]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.balkenschuh]]
- [[opencivil.verbindungen.arten.winkelverbinder]]
