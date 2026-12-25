---
erzeugt: a6c8dc84567b
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/holz_bild.py
> Ansicht und Schnitt eines Holzes mit Stiften.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/holz_bild.py)

## VERANTWORTUNG

Aus dem [[opencivil.verbindungen.arten.holzende#Holzende|Holzende]] das Bild in
den Wörtern von [[opencivil.verbindungen.zeichnung]]: oben die Ansicht von
der Seite, darunter der waagrechte Schnitt durch eine Reihe Stifte. Bleche in
Schlitzen ([[opencivil.verbindungen.arten.holz_bild#bild|bild]]) sind in der Ansicht verdeckt, Bleche aussen
([[opencivil.verbindungen.arten.holz_bild#bild_aussen|bild_aussen]], [[opencivil.verbindungen.arten.holz_bild#bild_genagelt|bild_genagelt]]) und Laschen ([[opencivil.verbindungen.arten.holz_bild#bild_laschen|bild_laschen]]) verdecken das Holz.
Gerechnet wird hier nichts.


## ACHSEN

x wie in der Form: 0 am Gelenk oder in der Mitte des Stosses, in das Holz hinein. In der Ansicht 0 an der
Achse des Holzes, im Schnitt 0 in der Mitte seiner Breite.

## Inhalt

### Beschlag

```python
class Beschlag(NamedTuple)
```

Was das Holz in der Ansicht hält: ein Blech oder eine Lasche.

- `rolle: Rolle`
- `hoehe: float`
- `mitte: float` – Seine Mitte über der Achse des Holzes, wie die Höhe in mm.
- `rand: float` – Hinter der letzten Spalte, mm.
- `zeichen: str`

### bild

```python
def bild(f: 'Form') -> List[Sicht]
```

Die Ansicht und darunter der Schnitt.

### bild_aussen

```python
def bild_aussen(f: 'Aussenform') -> List[Sicht]
```

Dasselbe mit den Blechen aussen.

### bild_laschen

```python
def bild_laschen(f: 'Stossform', tief: Optional[float]=None) -> List[Sicht]
```

Die eine Seite eines Stosses mit Laschen: so hoch wie das Holz, bis zu ihrem
eigenen Hirnholz – `tief`: so weit stecken Nägel im Holz, m.

### bild_genagelt

```python
def bild_genagelt(f: 'Nagelform') -> List[Sicht]
```

Mit Blechen aussen und Nägeln, die von jeder Seite her im Holz stecken bleiben.

### _reihen

```python
def _reihen(f: 'Holzende') -> List[float]
```

Die Höhe jeder Reihe über der Achse des Holzes, mm, von oben.

### _lagen

```python
def _lagen(f: 'Holzende', rand: float)
```

In mm: das Hirnholz, die Spalten, das Ende des Beschlags, das des Holzes im Bild.

### _ansicht

```python
def _ansicht(f: 'Holzende', am: Beschlag, vorne: bool) -> Sicht
```

Von der Seite – `vorne`: der Beschlag liegt vor dem Holz.

### _schnitt_aussen

```python
def _schnitt_aussen(f: 'Holzende', am: Beschlag, dicke: Mass, tief: Optional[float]=None) -> Sicht
```

Mit dem Beschlag auf beiden Seiten; `dicke` ist sein Mass, ab null. `tief`:
so weit stecken Nägel von jeder Seite her im Holz, mm – sonst gehen Bolzen durch.

### raum

```python
def raum(f: 'Form') -> Raumbild
```

Das Holz in Scheiben, zwischen ihnen die Schlitze mit den Blechen.

### _raum_aussen

```python
def _raum_aussen(f: 'Holzende', am: Beschlag, dicke: float, seiten: Tuple[float, ...]=(1.0,), tief: Optional[float]=None) -> Raumbild
```

Der Beschlag auf beiden Seiten, `dicke` und `tief` wie im Schnitt, mm.
`seiten`: das eine Holz, oder beide eines Stosses.

### raum_aussen

```python
def raum_aussen(f: 'Aussenform') -> Raumbild
```

### raum_laschen

```python
def raum_laschen(f: 'Stossform', tief: Optional[float]=None) -> Raumbild
```

Der ganze Stoss, mit beiden Hölzern.

### raum_genagelt

```python
def raum_genagelt(f: 'Nagelform') -> Raumbild
```


## Konstanten

- `MUTTER = 1.4` – Wie weit ein Bolzen im Schnitt über Blech und Mutter hinausreicht, mal seinem Durchmesser.
- `VOR = 1.0` – So weit steht ein bündiger Stabdübel im räumlichen Bild vor, mm.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.verbindungen.arten.aussenbleche]]
- [[opencivil.verbindungen.arten.holz_an_blech]]
- [[opencivil.verbindungen.arten.holzende]]
- [[opencivil.verbindungen.arten.laschenstoss]]
- [[opencivil.verbindungen.arten.lochblech]]
- [[opencivil.verbindungen.arten.schlitzblech]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.aussenbleche]]
- [[opencivil.verbindungen.arten.laschenstoss]]
- [[opencivil.verbindungen.arten.lochblech]]
- [[opencivil.verbindungen.arten.nagelstoss]]
- [[opencivil.verbindungen.arten.schlitzblech]]
