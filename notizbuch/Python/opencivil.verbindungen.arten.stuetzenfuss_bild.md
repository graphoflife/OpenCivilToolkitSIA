---
erzeugt: 27f03ac31283
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/stuetzenfuss_bild.py
> Ansicht und Grundriss eines Stützenfusses.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/stuetzenfuss_bild.py)

## VERANTWORTUNG

Aus der [[opencivil.verbindungen.arten.stuetzenfuss#Form|Form]] das Bild in
den Wörtern von [[opencivil.verbindungen.zeichnung]]: oben die Ansicht mit
Platte, Mörtel, Beton und Knagge, darunter der Grundriss mit der Fläche, die
unter der Platte drückt – sobald gerechnet ist, wie weit sie reicht.
Gerechnet wird hier nichts.


## ACHSEN

x in der Richtung der Querkraft, 0 in der Achse der Stütze. In der Ansicht 0
an der Oberfläche des Betons, im Grundriss in der Achse.

## Inhalt

### bild

```python
def bild(f: 'Form') -> List[Sicht]
```

Die Ansicht und darunter der Grundriss.

### _in_v

```python
def _in_v(f: 'Form', laengs_des_stegs: float, quer: float)
```

Zwei Masse, das erste in der Richtung von V.

### _beton_x

```python
def _beton_x(f: 'Form') -> float
```

Wie weit der Beton im Bild neben die Achse reicht, in der Richtung von V.

### _tief

```python
def _tief(f: 'Form') -> float
```

Wie tief der Beton im Bild unter die Fuge reicht.

### ansicht

```python
def ansicht(f: 'Form') -> Sicht
```

### _naehte

```python
def _naehte(s: Sicht, x: float, y: float, a: float) -> None
```

Die Kehlnähte beidseits eines Profils, bei negativem `a` unter der Platte.

### _moertel

```python
def _moertel(f: 'Form', s: Sicht, x_p: float, unten: float) -> None
```

Die Fuge unter der Platte, mit einer Lücke für die Knagge, die durch sie geht.

### grundriss

```python
def grundriss(f: 'Form', wirksam: Callable[['Form'], Sequence[Sequence[Punkt]]]) -> Sicht
```

### _wirksam

```python
def _wirksam(f: 'Form') -> List[List[Punkt]]
```

Der Umriss der wirksamen Fläche, ein breites I.

### raum

```python
def raum(f: 'Form') -> Raumbild
```


## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.verbindungen.arten.stuetzenfuss]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.einspannung_bild]]
- [[opencivil.verbindungen.arten.stuetzenfuss]]
