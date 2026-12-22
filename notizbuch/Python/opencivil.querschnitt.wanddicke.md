---
erzeugt: 3a59fa1fea03
art: modul
tags: [modul]
---
> [!abstract] opencivil/querschnitt/wanddicke.py
> wie dick die duennste Wand eines Querschnitts ist.
> Paket [[opencivil.querschnitt]] · [Quelltext](../../opencivil/querschnitt/wanddicke.py)

## VERANTWORTUNG

Die kleinste Dicke des Betons in seinem gezogenen Teil – der Steg eines
Plattenbalkens, die Platte eines Hohlkastens ([[opencivil.querschnitt.wanddicke#Waende|Waende]]). Gebraucht
fuer die rissaktive Dicke: massgebend ist die kleinste Abmessung des
Zuggurts (SIA 262:2025, 4.4.1.3).


## WO ES KEINE WAND GIBT

Ein voller Querschnitt ohne einspringende Ecke – Rechteck, Trapez, Kreis –
hat keine Waende, und [[opencivil.querschnitt.wanddicke#waende|waende]] gibt `None`: seine Dicke ist seine
Hoehe oder Breite. Kerben unter [[opencivil.querschnitt.wanddicke#Konstanten|KERBE]] der Flaeche zaehlen nicht.


## WIE GEMESSEN WIRD

Jede Randkante wird geteilt, wo ihr eine Ecke gegenueberliegt, und aus der
Mitte jedes Stuecks geht es senkrecht durch den Beton bis zum naechsten Rand.
So trifft es auch die Platte neben dem Steg. Unter Biegung zaehlen die
Stuecke, die nicht ganz gedrueckt sind. Der Rand ist der des Bauteils
([[opencivil.querschnitt.randzone#randkanten|randkanten]]): wo zwei Betone
aneinandergrenzen, geht es weiter.


## EINHEITEN

Die der Punkte, wie in [[opencivil.querschnitt.geometrie]].

## Inhalt

### Waende

```python
@dataclass(frozen=True)
class Waende
```

Ein Querschnitt mit Waenden: sein Rand in Stuecken, je mit der Dicke des Betons dahinter.

- `stuecke: Tuple[Tuple[Kante, float], ...]`

#### Waende.duennste

```python
def duennste(self, spannung: Optional[Spannung]=None) -> float
```

Die kleinste Dicke – mit `spannung` nur die im gezogenen Teil.

### waende

```python
@lru_cache(maxsize=64)
def waende(polygone: Tuple[Tuple[Punkt, ...], ...], eltern: Tuple[Optional[int], ...], traegt: Tuple[bool, ...]) -> Optional[Waende]
```

Die Waende eines Querschnitts aus Polygonen, wie
[[opencivil.querschnitt.randzone#flaechen_am_rand|flaechen_am_rand]] sie nimmt –
`None`, wenn er voll ist.

### _eigene_flaeche

```python
def _eigene_flaeche(i: int, polygone: Sequence[Sequence[Punkt]], eltern: Sequence[Optional[int]]) -> float
```

Die Flaeche eines Polygons ohne die, die in ihm liegen.

### _geteilt

```python
def _geteilt(kante: Kante, ecken: Sequence[Punkt]) -> Iterator[Kante]
```

Die Stuecke einer Kante zwischen den Stellen, denen eine Ecke gegenueberliegt.

### _treffer

```python
def _treffer(p: Punkt, r: Punkt, a: Punkt, b: Punkt) -> Optional[float]
```

Der Weg von `p` in Richtung `r` bis zur Kante a–b – nichts, wenn er sie verfehlt.


## Konstanten

- `KERBE = 0.01` – Um so viel darf der Beton kleiner sein als seine konvexe Huelle und gilt noch als voll.
- `NAHE = 1000.0 * TOLERANZ` – Was naeher liegt, gilt als am selben Ort.

## Braucht

- [[opencivil.querschnitt.geometrie]]
- [[opencivil.querschnitt.randzone]]

## Gebraucht von

- [[opencivil.nachweis.rissgroessen]]
