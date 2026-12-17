---
erzeugt: bb043887db52
art: modul
tags: [modul]
---
> [!abstract] opencivil/analytisch/extremwerte.py
> wo ein Verlauf am groessten und am kleinsten ist, wenn das feststeht.
> Paket [[opencivil.analytisch]] · [Quelltext](../../opencivil/analytisch/extremwerte.py)

## VERANTWORTUNG

Je Stab und Groesse – N, V, M, u_x, u_z, φ – die Stellen des groessten
und des kleinsten Werts, mit dem Wert als Formel: beim einfachen Balken
mit Gleichlast M = qL²/8 bei x = L/2. Nur, wo die Stelle nicht davon
abhaengt, wie die Zeichen zueinander stehen.


## WANN DIE STELLE FESTSTEHT

Ein Verlauf ist je Intervall ein Polynom in x, seine Koeffizienten
Formeln. Stehen alle Koeffizienten aller Intervalle eines Stabs im
Verhaeltnis reiner Zahlen zueinander, ist der Verlauf S·P(x): S eine
Formel, P ein Polynom mit Zahlen. Dann liegen Groesst- und Kleinstwert,
wo P am groessten und am kleinsten ist. Haengt ein Verhaeltnis von einer
Veraenderlichen ab – etwa F/(qL) beim Balken mit Gleichlast und
Einzellast, oder EA·L²/EI –, wandert die Stelle mit ihr: dann keine.
Unter «Vereinfachen» legt man die Verhaeltnisse fest, und die Stelle steht.


## KANDIDATEN

Die Enden jedes Intervalls – an einer Sprungstelle beide Seiten – und
die Nullstellen von P' darin ([[opencivil.algebra.nullstellen|nullstellen]]):
genau, wo es geht, sonst «≈». Gerechnet wird in t = x/ℓ, dem Anteil der
Stablaenge ℓ: dessen Grenzen sind Brueche, auch bei einem schraegen Stab.


## GROESST UND KLEINST

heissen die beiden nur, wo das Vorzeichen von S feststeht
([[opencivil.algebra.quotient#Quotient.sicheres_vorzeichen|sicheres_vorzeichen]]: jedes Zeichen
und jedes Verhaeltnis gilt als positiv). Sonst sind es zwei Extremwerte,
ohne dass feststeht, welcher der groessere ist.

## Inhalt

### Stelle

```python
@dataclass(frozen=True)
class Stelle
```

Wo auf dem Stab: `x` in Vielfachen von L ab dem Anfang – genau, oder nur `naeherung`.

- `x: Optional[Koeffizient]`
- `naeherung: float`

#### Stelle.genau

```python
@property
def genau(self) -> bool
```

### Extremwert

```python
@dataclass(frozen=True)
class Extremwert
```

Ein groesster, kleinster oder sonst extremer Wert: `form·faktor` an
seinen Stellen – oder ueberall derselbe.

- `art: str`
- `stellen: Tuple[Stelle, ...]`
- `form: Quotient`
- `faktor: Faktor`

#### Extremwert.genau

```python
@property
def genau(self) -> bool
```

#### Extremwert.wert

```python
@property
def wert(self) -> Optional[Quotient]
```

Der Wert als Formel – None, wo er nur genaehert ist.

#### Extremwert.heisst

```python
@property
def heisst(self) -> str
```

Wie er heisst: grösst, kleinst, Extremwert oder überall.

### Extreme

```python
@dataclass(frozen=True)
class Extreme
```

Die Extremwerte einer Groesse auf einem Stab – keine, wo die Stelle nicht feststeht.

- `werte: Tuple[Extremwert, ...] = ()`
- `unklar: bool = False` – Die Stelle haengt davon ab, wie die Zeichen zueinander stehen (WANN DIE STELLE FESTSTEHT).
- `null: bool = False` – Der Verlauf ist ueberall null.

### extreme

```python
def extreme(intervalle: Sequence[Intervall], feld: str) -> Extreme
```

Die Extremwerte von `feld` ([[opencivil.analytisch.extremwerte#Konstanten|GROESSEN]]) auf einem Stab aus seinen Intervallen.

### extreme_des_falls

```python
def extreme_des_falls(verlaeufe: Dict[str, List[Intervall]]) -> Dict[str, Dict[str, Extreme]]
```

Je Stab und Groesse seine Extremwerte.

### _primitiv

```python
def _primitiv(c: Quotient) -> Quotient
```

`c` ohne die Zahl, die alle Koeffizienten seines Zaehlers teilen – der erste positiv.

### _inhalt

```python
def _inhalt(zahlen: Sequence[Koeffizient], leit: Koeffizient) -> Koeffizient
```

Ein Bruch, der alle ganz laesst, mit dem Vorzeichen von `leit` – mit Wurzeln `leit`.

### _vielfaches

```python
def _vielfaches(a: Quotient, b: Quotient) -> Optional[Koeffizient]
```

Die Zahl λ mit `a = λ·b` – None, wo es keine gibt. Ohne ggT: ueber Kreuz malgenommen.

### _rational

```python
def _rational(t: Koeffizient) -> Fraction
```

Eine Stelle als Anteil der Stablaenge – ein Bruch, so liegen Knoten und Lasten.

### _wert

```python
def _wert(k: Sequence[Koeffizient], t)
```

`Σ k_j·t^j` nach Horner – genau bei einer genauen Stelle, sonst als Kommazahl.

### _kandidaten

```python
def _kandidaten(in_t) -> List[Tuple[object, Faktor]]
```

Je Kandidat `(t, P(t))` – t genau oder als Kommazahl (KANDIDATEN).

### _einordnen

```python
def _einordnen(kandidaten: List[Tuple[object, Faktor]], form: Quotient, laenge: Koeffizient) -> Tuple[Extremwert, ...]
```

Groesster und kleinster Wert von P mit ihren Stellen, benannt nach dem Vorzeichen von S.

### _gleich

```python
def _gleich(a: Faktor, b: Faktor) -> bool
```

Genau gleich – mit einer Kommazahl dabei bis auf ihre Genauigkeit.

### _stellen

```python
def _stellen(kandidaten, wert: Faktor, laenge: Koeffizient) -> Tuple[Stelle, ...]
```

Die Stellen, an denen P `wert` hat – jede einmal, der Lage nach.


## Konstanten

- `GROESSEN = (('N', 'kraft', 'N'), ('V', 'kraft', 'V'), ('M', 'moment', 'M'), ('ux…` – Die Groessen eines Verlaufs: `(Feld des Intervalls, Art, LaTeX)`.
- `_T = 't'` – Die Veraenderliche, in der gesucht wird: der Anteil der Stablaenge.

## Braucht

- [[opencivil.algebra]]
- [[opencivil.algebra.nullstellen]]
- [[opencivil.analytisch.verlauf]]
- [[opencivil.core.sprache]]

## Gebraucht von

- [[opencivil.analytisch.darstellung]]
- [[opencivil.analytisch.herleitung]]
- [[opencivil.analytisch.werk]]
- [[opencivil.web.analytischdaten]]
