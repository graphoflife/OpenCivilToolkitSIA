---
erzeugt: 2ac92eea2639
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/mittel/holz_an_holz.py
> Stifte, die nur durch Holz gehen (SIA 265:2012).
> Paket [[opencivil.verbindungen.mittel]] · [Quelltext](../../opencivil/verbindungen/mittel/holz_an_holz.py)

## VERANTWORTUNG

Der Hilfswert k_β je Fuge, wo Holz an Holz liegt (Anhang A.1, Tabelle 41).
Was ein Stift sonst braucht – Lochleibung, Fliessmoment, Widerstand –,
steht in [[opencivil.verbindungen.mittel.stabduebel|.stabduebel]].


## EINHEITEN

Wie dort: d, Dicken und Festigkeiten sind mm und N/mm² beim Rechnen.

## Inhalt

### Laschenlagen

```python
@dataclass(frozen=True)
class Laschenlagen
```

Ein Mittelholz zwischen zwei Seitenhölzern, je ihre Dicke, m.

- `t_1: float`
- `t_2: float`
- `bleche: ClassVar[int] = 0`
- `fugen: ClassVar[int] = 2`

#### Laschenlagen.trag

```python
@property
def trag(self) -> 'type[Stifttrag]'
```

### Einzellagen

```python
@dataclass(frozen=True)
class Einzellagen
```

Zwei Hölzer aneinander, je ihre Dicke, m.

- `t_1: float`
- `t_2: float`
- `bleche: ClassVar[int] = 0`
- `fugen: ClassVar[int] = 1`

#### Einzellagen.trag

```python
@property
def trag(self) -> 'type[Stifttrag]'
```

### _mit_knick

```python
def _mit_knick(t: float, knick: float, voll: float) -> float
```

Welcher Teil von k_β bei der Dicke `t` da ist, in Geraden über 0, `knick` und `voll`.

### Holztrag

```python
@dataclass(frozen=True)
class Holztrag(Stifttrag)
```

Zwei Hölzer an einer Fuge, Tabelle 41: das Seitenholz hat einen Knick, und
es zählt der kleinere Hilfswert.

- `STELLEN: ClassVar[Tuple[str, str]]` – Die Normstellen am ersten und am zweiten Holz.
- `VERHAELTNIS: ClassVar[str]`

#### Holztrag.beta

```python
@property
def beta(self) -> float
```

f_h,2,k zu f_h,1,k.

#### Holztrag.k_voll

```python
@property
def k_voll(self) -> float
```

#### Holztrag.dicke_aussen

```python
@property
def dicke_aussen(self) -> float
```

(√(β/(1 + β)) + 1) · √(f_u,k/f_h,1,k) · d^0.8, mm.

#### Holztrag.t_knick

```python
@property
def t_knick(self) -> float
```

t_1,1.

#### Holztrag.t_voll

```python
@property
def t_voll(self) -> float
```

t_1,2.

#### Holztrag.k_aussen

```python
@property
def k_aussen(self) -> float
```

#### Holztrag.k_innen

```python
@property
def k_innen(self) -> float
```

Der Hilfswert am zweiten Holz.

#### Holztrag.k_summe

```python
@property
def k_summe(self) -> float
```

#### Holztrag.hilfswerte_schreiben

```python
def hilfswerte_schreiben(self, p, w, d, f_uk, f_h) -> Wert
```

#### Holztrag.innen_schreiben

```python
def innen_schreiben(self, p: Protokoll, w: Zwischenwerte, k_voll: Wert, zahlen: Any) -> Wert
```

Der Hilfswert am zweiten Holz.

#### Holztrag.summe_schreiben

```python
def summe_schreiben(self, p: Protokoll, summe: Wert, zahlen: Any) -> None
```

Der Hilfswert aller Fugen, aus denen `a` und `b` der beiden Hölzer.

#### Holztrag._mit_knick_schreiben

```python
def _mit_knick_schreiben(self, p: Protokoll, w: Zwischenwerte, nummer: int, k_voll: Wert, zahlen: Any, klammer: str, werte: Tuple[float, float, float, float], titel: Tuple[str, str, str], namen: Tuple[str, str]) -> Wert
```

Die Dicken mit Knick und der Hilfswert dazu am Holz `nummer`:
`werte` sind seine Dicke in m, Knick und volle Dicke in mm und k_β.

### Laschentrag

```python
@dataclass(frozen=True)
class Laschentrag(Holztrag)
```

Ein Holz zwischen zwei anderen ([[opencivil.verbindungen.mittel.holz_an_holz#Laschenlagen|Laschenlagen]]): das Mittelholz hat keinen Knick.

- `lagen: Laschenlagen`
- `STELLEN = (REFERENZ_SEITE, REFERENZ_MITTE)`
- `VERHAELTNIS = T('Mittelholz zu Seitenholz')`

#### Laschentrag.t_voll_innen

```python
@property
def t_voll_innen(self) -> float
```

t_2,2.

#### Laschentrag.k_innen

```python
@property
def k_innen(self) -> float
```

#### Laschentrag.duktil

```python
@property
def duktil(self) -> bool
```

#### Laschentrag.innen_schreiben

```python
def innen_schreiben(self, p, w, k_voll, zahlen) -> Wert
```

#### Laschentrag.summe_schreiben

```python
def summe_schreiben(self, p, summe, zahlen) -> None
```

### Einzeltrag

```python
@dataclass(frozen=True)
class Einzeltrag(Holztrag)
```

Zwei Hölzer aneinander ([[opencivil.verbindungen.mittel.holz_an_holz#Einzellagen|Einzellagen]]): beide haben den Knick eines Seitenholzes.

- `lagen: Einzellagen`
- `STELLEN = REFERENZ_EINZELN`
- `VERHAELTNIS = T('Zweites Holz zum ersten')`

#### Einzeltrag.dicke_innen

```python
@property
def dicke_innen(self) -> float
```

(1/√(1 + β) + 1) · √(f_u,k/f_h,2,k) · d^0.8, mm.

#### Einzeltrag.k_innen

```python
@property
def k_innen(self) -> float
```

#### Einzeltrag.duktil

```python
@property
def duktil(self) -> bool
```

#### Einzeltrag.innen_schreiben

```python
def innen_schreiben(self, p, w, k_voll, zahlen) -> Wert
```

#### Einzeltrag.summe_schreiben

```python
def summe_schreiben(self, p, summe, zahlen) -> None
```


## Konstanten

- `REFERENZ_SEITE = 'SIA 265:2012, Tabelle 41, (120)'`
- `REFERENZ_MITTE = 'SIA 265:2012, Tabelle 41, (121)'`
- `REFERENZ_KLEINER = 'SIA 265:2012, Anhang A.1, (118)'`
- `REFERENZ_EINZELN = ('SIA 265:2012, Tabelle 41, (124)', 'SIA 265:2012, Tabelle 41, (125)')` – Dasselbe, wo nur zwei Hölzer aneinander liegen.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.verbindungen.mittel.stabduebel]]

## Gebraucht von

- [[opencivil.verbindungen.arten.gekreuzt]]
- [[opencivil.verbindungen.arten.laschenstoss]]

## Formeln aus diesem Modul

- [[Hilfswert der Scherfuge zweier Hölzer]] · `Einzeltrag.summe_schreiben`
- [[Hilfswert eines Mittelholzes an Holz]] · `Laschentrag.innen_schreiben`
- [[Hilfswert eines Seitenholzes an Holz]] · `Holztrag._mit_knick_schreiben`
- [[Hilfswert zweier dicker Hölzer]] · `Holztrag.hilfswerte_schreiben`
- [[Hilfswerte aller Scherfugen, Holz an Holz]] · `Laschentrag.summe_schreiben`
- [[Mittelholz an Holz, volle Dicke]] · `Laschentrag.innen_schreiben`
- [[Seitenholz an Holz, ab dem der Stift sich biegt]] · `Holztrag._mit_knick_schreiben`
- [[Seitenholz an Holz, volle Dicke]] · `Holztrag._mit_knick_schreiben`
- [[Verhältnis der Lochleibungsfestigkeiten zweier Hölzer]] · `Holztrag.hilfswerte_schreiben`
- [[Zweites Holz an Holz, volle Dicke]] · `Holztrag._mit_knick_schreiben`
