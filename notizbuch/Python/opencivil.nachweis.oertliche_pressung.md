---
erzeugt: de8b168b067e
art: modul
tags: [modul]
---
> [!abstract] opencivil/nachweis/oertliche_pressung.py
> die örtliche Pressung unter einer Teilfläche (SIA 262:2025, 4.2.1.11).
> Paket [[opencivil.nachweis]] · [Quelltext](../../opencivil/nachweis/oertliche_pressung.py)

## VERANTWORTUNG

Um wie viel f_cd unter einer gleichmässig belasteten Teilfläche steigen
darf: `k_c = √(A_c1/A_c0) ≤ 3.0` (32). A_c0 ist die Teilfläche a_0 × b_0
auf einem Bauteil a × b der Höhe h, so gelegt, dass `a − a_0 ≤ b − b_0`;
A_c1 die Fläche, über die sich die Last verteilt, mit `a_1 = min(a; h)`
und `b_1 = b_0 + a_1 − a_0` (Figur 15). Eine Kreisfläche sinngemäss: ihr
Durchmesser wächst auf `min(a; h)`. Unter einem langen Streifen, je Meter,
wächst nur die Breite: `k_c = √(a_1/a_0)`.

Ein k_c unter eins erhöht nichts: dann gilt f_cd.


## EINHEITEN

SI-Basis: m.

## Inhalt

### Teilflaeche

```python
@dataclass(frozen=True)
class Teilflaeche
```

Die Teilfläche und die Fläche, über die sich ihre Last verteilt.
`rund`: a_0 und a_1 sind Durchmesser; `streifen`: je Meter, ohne b.

- `a_0: float`
- `b_0: float`
- `a: float` – Die Seite des Bauteils parallel zu a_0.
- `a_1: float`
- `b_1: float`
- `rund: bool = False`
- `streifen: bool = False`

#### Teilflaeche.A_c0

```python
@property
def A_c0(self) -> float
```

#### Teilflaeche.A_c1

```python
@property
def A_c1(self) -> float
```

#### Teilflaeche.k_c

```python
@property
def k_c(self) -> float
```

`√(A_c1/A_c0)`, zwischen eins und drei.

### rechteck

```python
def rechteck(*, c_x: float, c_y: float, B_x: float, B_y: float, h: float) -> Teilflaeche
```

Die Teilfläche c_x × c_y auf dem Bauteil B_x × B_y × h, so gedreht, dass a − a_0 ≤ b − b_0.

### kreis

```python
def kreis(*, D: float, B_x: float, B_y: float, h: float) -> Teilflaeche
```

Ein Kreis vom Durchmesser D: er wächst sinngemäss auf `min(a; h)`, a die kürzere Seite.

### streifen

```python
def streifen(*, c: float, B: float, h: float) -> Teilflaeche
```

Ein Streifen der Breite c auf einem Bauteil der Breite B, je Meter.


## Konstanten

- `REFERENZ = 'SIA 262:2025, 4.2.1.11, (32)'`
- `REFERENZ_FIGUR = 'SIA 262:2025, 4.2.1.11, Figur 15'`
- `HOECHSTENS = 3.0` – Höchstens so viel (32).

## Gebraucht von

- [[opencivil.fundament.konstruktiv]]
