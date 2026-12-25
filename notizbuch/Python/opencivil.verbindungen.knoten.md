---
erzeugt: 6e729d5fe860
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/knoten.py
> woraus ein geschweisster Rahmenknoten für seine Nachweise besteht.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/knoten.py)

## VERANTWORTUNG

Was jeder Flansch des Trägers an der Stütze trägt ([[opencivil.verbindungen.knoten#Stelle|Stelle]]), was dazu
der Steg, das Schubfeld und die Nähte ([[opencivil.verbindungen.knoten#Knoten|Knoten]]), und wie sich N, V und
M darauf verteilen ([[opencivil.verbindungen.knoten#Knoten.wirkung|Knoten.wirkung]]). Davon lesen die Nachweise
([[opencivil.verbindungen.nachweise_knoten|.nachweise_knoten]]).


## DAS MODELL (SIA 263:2013, 6.6.2)

Das Moment geht als Kräftepaar durch die beiden Flansche und mit dem Teil, den
der Steg elastisch trägt. N geht je zur Hälfte durch die Flansche, V durch den
Steg. Wie viel vom Moment der Steg nimmt, steht im gleichen Verhältnis zu
seinem Widerstand wie M zu M_Rd: so ist jeder Teil gleich stark ausgenützt.


## DAS SCHUBFELD (6.6.3)

Das Kräftepaar M/z, dazu N/2: so viel ist es höchstens, wenn die Stütze über
oder unter dem Knoten keine Querkraft hat. Die Querkraft der Stütze selbst
entlastet das Schubfeld in der Regel; abgezogen wird sie nicht (nach Vorgabe).


## EINHEITEN

SI-Basis; N als Zug positiv, M mit Zug unten positiv.

## Inhalt

### Stelle

```python
@dataclass(frozen=True)
class Stelle
```

Wo ein Flansch des Trägers auf die Stütze trifft, und was dort trägt, N.

- `kurz: str` – Der Index – leer, wo beide Flansche gleich viel tragen.
- `b_w: float` – Die Breite, auf der der Steg der Stütze mitträgt.
- `F_w: float` – Was er dort trägt, mit den Rippen zusammen.
- `b_f: float` – Die Breite, auf der der Flansch des Trägers mitträgt.
- `F_f: float`
- `druck: Tuple[Optional[Ausweichen], Optional[Rippenknicken]]` – Wann der Steg ausweicht oder, mit Rippen, wann sie knicken.

#### Stelle.F_D

```python
@property
def F_D(self) -> float
```

Was unter Druck stabil bleibt.

#### Stelle.H

```python
def H(self, druck: bool) -> float
```

Was der Flansch hier überträgt.

### Knotenkraefte

```python
class Knotenkraefte(NamedTuple)
```

Was eine Kombination im Knoten bewirkt, N und Nm.

- `N: float`
- `V: float`
- `M: float`
- `M_Rd: float` – Der Biegewiderstand mit diesem N – null, wo N allein schon zu viel ist.
- `M_w: float` – Der Teil des Moments im Steg des Trägers.
- `H: float` – Die Kraft im stärker belasteten Flansch.
- `V_Kn: float` – Der Schub im Schubfeld.

#### Knotenkraefte.naht

```python
@property
def naht(self) -> Schnittkraefte
```

Was die Naht am Steg des Trägers überträgt.

### Flanschnaht

```python
@dataclass(frozen=True)
class Flanschnaht
```

Kehlnähte an einem Flansch des Trägers, aussen durchgehend, innen neben Steg und Ausrundung.

- `b: float` – Die Breite, auf der er mitträgt: so lang zählt eine Naht höchstens.
- `t_w: float`
- `r: float`

#### Flanschnaht.laenge

```python
@property
def laenge(self) -> float
```

### Rippe

```python
@dataclass(frozen=True)
class Rippe
```

Ein Rippenpaar und seine Nähte.

- `A: float` – Was von beiden am Flansch der Stütze aufsteht.
- `anteil: float` – Welchen Teil einer Flanschkraft das Paar nimmt – den Rest der Steg.
- `l_f: float` – Die Länge einer Naht am Flansch der Stütze.
- `l_w: float` – Die am Steg.

### Stegbleche

```python
@dataclass(frozen=True)
class Stegbleche
```

Bleche, auf den Steg der Stütze geschweisst.

- `n: int`
- `t: float`
- `b: float`
- `V: float` – Was sie zum Schubfeld beitragen.

### Knoten

```python
@dataclass(frozen=True)
class Knoten
```

Was ein Rahmenknoten trägt.

- `z: float` – Zwischen den Achsen der Flansche des Trägers.
- `M_w: float` – Was der Steg des Trägers vom Moment trägt.
- `oben: Stelle`
- `unten: Stelle`
- `schub: Schubwiderstand` – Der Steg der Stütze, in mm und N/mm².
- `V_S: float` – Was er im Schubfeld trägt.
- `naht: Nahtpaar` – Die Naht am Steg des Trägers.
- `flanschnaht: Optional[Flanschnaht] = None` – Ohne, wo die Flansche durchgeschweisst sind.
- `rippe: Optional[Rippe] = None`
- `bleche: Optional[Stegbleche] = None`

#### Knoten.V_Rd

```python
@property
def V_Rd(self) -> float
```

#### Knoten.stellen

```python
@property
def stellen(self) -> Tuple[Stelle, ...]
```

Je verschiedene Stelle eine.

#### Knoten.flansche

```python
def flansche(self, M: float) -> Tuple[Stelle, Stelle]
```

Der gezogene und der gedrückte Flansch unter `M`.

#### Knoten.fuer_das_moment

```python
def fuer_das_moment(self, N: float, M: float) -> Tuple[float, float]
```

Was dem gezogenen und dem gedrückten Flansch bleibt, nachdem jeder die Hälfte von N hat.

#### Knoten.ohne_moment

```python
def ohne_moment(self, N: float) -> float
```

Was der schwächere Flansch trägt, wenn nur `N` wirkt.

#### Knoten.M_Rd

```python
def M_Rd(self, N: float, M: float) -> float
```

Der Biegewiderstand (6.6.2.3) neben `N` – null, wo schon `N` zu viel
ist. Der plastische Widerstand des Trägers, die Grenze der Norm, liegt
immer darüber: die Flansche tragen höchstens ganz, der Steg nur elastisch.

#### Knoten.wirkung

```python
def wirkung(self, N: float, V: float, M: float) -> Knotenkraefte
```


## Braucht

- [[opencivil.stahlbau.schub]]
- [[opencivil.verbindungen.bausteine]]
- [[opencivil.verbindungen.gruppe]]
- [[opencivil.verbindungen.mittel.krafteinleitung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.rahmenknoten]]
- [[opencivil.verbindungen.nachweise_knoten]]
