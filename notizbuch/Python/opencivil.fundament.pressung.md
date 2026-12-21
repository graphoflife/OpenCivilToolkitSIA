---
erzeugt: 3ad57f8d043e
art: modul
tags: [modul]
---
> [!abstract] opencivil/fundament/pressung.py
> die Sohlpressung eines steifen Fundaments: eben, mit klaffender Fuge.
> Paket [[opencivil.fundament]] · [Quelltext](../../opencivil/fundament/pressung.py)

## VERANTWORTUNG

Aus N und den Momenten an der Sohle die Pressung, eben über der Sohle –
bei steifen, gedrungenen Fundamenten gleichmässig oder trapezförmig (SIA
267:2013, 8.4.4.5; Lang, Huder, Amann, Puzrin, Kap. 11.4). Wo die Ebene
negativ würde, klafft die Fuge: es trägt nur der Teil der Sohle, auf dem
sie positiv ist, und sie muss dort allein N und beide Momente halten. Dazu
die Kraft und die Momente der Pressung über einem Teil der Sohle – jenseits
eines Schnitts, innerhalb eines Nachweisschnitts –, genau über Vielecke
integriert.


## DIE PRESSUNG ([[opencivil.fundament.pressung#Pressung|Pressung]])

`σ(x, y) = σ_0 + k_x · x + k_y · y`, wo das positiv ist, sonst null. Die
Sohle ist das Rechteck B_x × B_y um die Achse, beim Streifen B × 1 m.
`M_x = N · e_x` erhöht die Pressung am Rand +x, `M_y` am Rand +y.


## GERECHNET ([[opencivil.fundament.pressung#sohlpressung|sohlpressung]])

- Liegt die Resultierende im Kern (`|e_x|/B_x + |e_y|/B_y ≤ 1/6`), trägt
  die ganze Sohle: `σ = N/A + M_x · x/I_y + M_y · y/I_x`.
- Ausserhalb, auf einer Achse, das Dreieck des Buchs: die Länge
  `3 · (B/2 − |e|)`, am Rand `2 · N / (3 · B_quer · (B/2 − |e|))`.
- Sonst, zweiachsig: die drei Gleichungen des Gleichgewichts
  (`∫σ = N`, `∫x·σ = M_x`, `∫y·σ = M_y` über der gedrückten Fläche)
  mit Newton gelöst. Weil σ am Rand der gedrückten Fläche null ist, hat
  die Jacobi-Matrix keine Randglieder: sie ist die Matrix der Flächen-
  momente der gedrückten Fläche, und ein Schritt ist das lineare Problem
  auf der gedrückten Fläche des letzten. Jede Fläche ist ein Vieleck, ihre
  Momente sind genau.
Ohne Druck (N ≤ 0) oder mit der Resultierenden ausserhalb der Sohle gibt
es kein Gleichgewicht: `None`.


## EINHEITEN

SI-Basis: m, N, Pa.

## Inhalt

### Momente

```python
@dataclass(frozen=True)
class Momente
```

Die Flächenmomente eines Vielecks: ∫1, ∫x, ∫y, ∫x², ∫x·y, ∫y² über seine Fläche.

- `A: float = 0.0`
- `S_x: float = 0.0`
- `S_y: float = 0.0`
- `I_xx: float = 0.0`
- `I_xy: float = 0.0`
- `I_yy: float = 0.0`

### momente

```python
def momente(punkte: Sequence[Punkt]) -> Momente
```

Die Flächenmomente eines Vielecks gegen den Uhrzeigersinn (Green) – leer: null.

### rechteck

```python
def rechteck(x0: float, x1: float, y0: float, y1: float) -> List[Punkt]
```

Ein Rechteck gegen den Uhrzeigersinn.

### Pressung

```python
@dataclass(frozen=True)
class Pressung
```

Die Pressung unter der Sohle – siehe Dateikopf. In Pa, m.

- `sigma_0: float`
- `k_x: float`
- `k_y: float`
- `B_x: float`
- `B_y: float`

#### Pressung.sohle

```python
@property
def sohle(self) -> List[Punkt]
```

#### Pressung.ebene

```python
def ebene(self, x: float, y: float=0.0) -> float
```

Die Ebene, auch wo sie negativ ist.

#### Pressung.sigma

```python
def sigma(self, x: float, y: float=0.0) -> float
```

Die Pressung am Punkt – null, wo die Fuge klafft.

#### Pressung.gedrueckt

```python
def gedrueckt(self, punkte: Optional[Sequence[Punkt]]=None) -> List[Punkt]
```

Was von `punkte` – ohne: von der Sohle – gedrückt ist: wo die Ebene nicht negativ ist.

#### Pressung.ecken

```python
@property
def ecken(self) -> List[float]
```

Die Ebene an den vier Ecken der Sohle.

#### Pressung.maximum

```python
@property
def maximum(self) -> float
```

#### Pressung.minimum

```python
@property
def minimum(self) -> float
```

Die kleinste Pressung – null, wo die Fuge klafft.

#### Pressung.klafft

```python
@property
def klafft(self) -> bool
```

#### Pressung.A_gedrueckt

```python
@property
def A_gedrueckt(self) -> float
```

#### Pressung.ueber

```python
def ueber(self, punkte: Sequence[Punkt]) -> Tuple[float, float, float]
```

Über dem Vieleck `punkte` (gegen den Uhrzeigersinn): die Kraft ∫σ und
die Momente ∫x·σ, ∫y·σ der Pressung – nur wo sie drückt.

#### Pressung.jenseits

```python
def jenseits(self, r: Richtung, s: float, seite: int) -> Tuple[float, float]
```

Kraft und Moment der Pressung jenseits des Schnitts quer zu `r` im
Abstand `s` von der Achse, auf der Seite `seite` (+1 oder −1): die
Querkraft am Schnitt und das Moment um ihn, über die ganze Breite.

### _linear

```python
def _linear(N: float, M_x: float, M_y: float, B_x: float, B_y: float) -> Pressung
```

Die ganze Sohle trägt: σ = N/A + M_x·x/I_y + M_y·y/I_x.

### _dreieck

```python
def _dreieck(N: float, M: float, B: float, B_quer: float, r: Richtung, B_x: float, B_y: float) -> Pressung
```

Die Fuge klafft, die Resultierende liegt auf einer Achse: das Dreieck des Buchs.

### _newton

```python
def _newton(N: float, M_x: float, M_y: float, B_x: float, B_y: float) -> Optional[Pressung]
```

Die klaffende Fuge, zweiachsig: Newton über die gedrückte Fläche – siehe Dateikopf.

### _loesen

```python
def _loesen(a: Tuple[Tuple[float, ...], ...], b: Tuple[float, ...]) -> Optional[Tuple[float, ...]]
```

Ein lineares System 3 × 3 nach Cramer – `None`, wo es singulär ist.

### sohlpressung

```python
def sohlpressung(N: float, M_x: float, M_y: float, B_x: float, B_y: float) -> Optional[Pressung]
```

Die Pressung unter der Sohle B_x × B_y aus N (Druck positiv) und den
Momenten – `None` ohne Gleichgewicht: ohne Druck oder mit der
Resultierenden auf oder ausserhalb des Rands der Sohle.

### streifenpressung

```python
def streifenpressung(N: float, M: float, B: float) -> Optional[Pressung]
```

Die Pressung unter einem Streifen der Breite B, je Meter: N in N/m, M in Nm/m.

### steifigkeit

```python
def steifigkeit(*, E: float, M_E: float, d: float, l: float) -> float
```

Die relative Steifigkeit `K = (1/12) · (E/M_E) · (d/l)³` des Buchs
(Kap. 11.3): `E` des Fundaments, `M_E` des Bodens, `d` die Dicke,
`l` die Länge in der Richtung, um die es geht.

### pohl_w

```python
def pohl_w(e_x_bezogen: float, e_y_bezogen: float) -> Optional[float]
```

Der Beiwert w der Tabelle G des Buchs: die grösste Pressung, bezogen auf
N/A, bei der Ausmitte `e_x/B_x`, `e_y/B_y` – für die Probe.


## Konstanten

- `GENAU = 1e-10` – Wie genau das Gleichgewicht stehen muss, bezogen auf N und N·B.
- `SCHRITTE = 200` – Wie oft Newton höchstens rechnet.
- `STARR = 0.1` – Ab dieser relativen Steifigkeit K gilt ein Fundament als starr (Kap. 11.3 des Buchs): dann darf die Pressung eben angenommen werden.
- `REFERENZ_STEIFIGKEIT = 'Kap. 11.3'`
- `REFERENZ_EBEN = 'SIA 267:2013, 8.4.4.5; Kap. 11.4'`

## Braucht

- [[opencivil.core.ebene]]
- [[opencivil.querschnitt.platte]]

## Gebraucht von

- [[opencivil.fundament.ausbildung]]
- [[opencivil.fundament.bauteil]]
- [[opencivil.fundament.herleitung]]
- [[opencivil.fundament.schnitte]]
- [[opencivil.fundament.uebersicht]]
- [[opencivil.web.fundamentdaten]]
