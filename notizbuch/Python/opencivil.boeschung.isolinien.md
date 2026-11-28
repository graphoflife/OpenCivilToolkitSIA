---
erzeugt: ba8d4cfa71bb
art: modul
tags: [modul]
---
> [!abstract] opencivil/boeschung/isolinien.py
> Linien gleichen Werts über einem Raster.
> Paket [[opencivil.boeschung]] · [Quelltext](../../opencivil/boeschung/isolinien.py)

## VERANTWORTUNG

Wo ein Wert, gegeben an den Punkten eines Rasters, eine Stufe kreuzt
([[opencivil.boeschung.isolinien#isolinien|isolinien]]) – je Stufe ihre Linien als Linienzüge –, und welche
Stufen ein Bild zeigt ([[opencivil.boeschung.isolinien#stufen|stufen]]). Gebraucht für das Farbfeld der
Suchraster: je Mittelpunkt das kleinste F seiner Radien. Gerechnet wird
hier, nicht in der Seite: sie zeichnet nur.


## DAS VERFAHREN (Marching Squares)

Jede Zelle zwischen vier benachbarten Punkten wird für sich betrachtet. Wo
der Wert längs einer ihrer Seiten die Stufe kreuzt, liegt ein Punkt der
Linie, linear zwischen den beiden Ecken; zwei solche Punkte verbindet eine
Strecke. Kreuzt die Linie alle vier Seiten – die Ecken liegen über Kreuz
höher und tiefer –, entscheidet der Mittelwert der Ecken, welche Paare
zusammengehören. Eine Zelle mit einer Ecke ohne Wert bleibt leer. Danach
werden die Strecken an ihren Enden zu Linienzügen verbunden.


## EINHEITEN

Die Orte in den Einheiten des Rasters, die Werte und Stufen in denen der Werte.

## Inhalt

### stufen

```python
def stufen(von: float, bis: float, hoechstens: int=8) -> List[float]
```

Runde Stufen zwischen `von` und `bis`, beide ausgenommen: im
kleinsten Abstand aus [[opencivil.boeschung.isolinien#Konstanten|SCHRITTE]], der höchstens `hoechstens` gibt.

### isolinien

```python
def isolinien(punkte: Sequence[Sequence[Punkt]], werte: Sequence[Sequence[Optional[float]]], stufe: float) -> List[List[Punkt]]
```

Die Linien, auf denen der Wert gleich `stufe` ist: `punkte[j][i]` die
Orte des Rasters, `werte[j][i]` der Wert dort – None oder ∞, wo es
keinen gibt.

### _zelle

```python
def _zelle(ecken: List[Punkt], w: List[float], stufe: float) -> List[Tuple[Punkt, Punkt]]
```

Die Strecken der Linie in einer Zelle – siehe Dateikopf.

### _verbinden

```python
def _verbinden(strecken: List[Tuple[Punkt, Punkt]]) -> List[List[Punkt]]
```

Die Strecken, an ihren Enden zu Linienzügen verbunden.


## Konstanten

- `Punkt = Tuple[float, float]` – Ein Punkt, `(x, y)`.
- `SCHRITTE = (1.0, 2.0, 2.5, 5.0)` – Die Abstände der Stufen, die ein Bild nimmt: diese mal einer Zehnerpotenz.

## Gebraucht von

- [[opencivil.web.boeschungsdaten]]
