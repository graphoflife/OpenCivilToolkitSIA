---
erzeugt: 56f0d315f715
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

### Laschentrag

```python
@dataclass(frozen=True)
class Laschentrag(Stifttrag)
```

Ein Holz zwischen zwei anderen ([[opencivil.verbindungen.mittel.holz_an_holz#Laschenlagen|Laschenlagen]]), Tabelle 41: das
Seitenholz hat einen Knick, das Mittelholz wächst geradlinig, und es zählt
der kleinere Hilfswert.

- `lagen: Laschenlagen`

#### Laschentrag.beta

```python
@property
def beta(self) -> float
```

f_h,2,k zu f_h,1,k.

#### Laschentrag.k_voll

```python
@property
def k_voll(self) -> float
```

#### Laschentrag.dicke_aussen

```python
@property
def dicke_aussen(self) -> float
```

(√(β/(1 + β)) + 1) · √(f_u,k/f_h,1,k) · d^0.8, mm.

#### Laschentrag.t_knick

```python
@property
def t_knick(self) -> float
```

t_1,1.

#### Laschentrag.t_voll

```python
@property
def t_voll(self) -> float
```

t_1,2.

#### Laschentrag.t_voll_innen

```python
@property
def t_voll_innen(self) -> float
```

t_2,2.

#### Laschentrag.k_aussen

```python
@property
def k_aussen(self) -> float
```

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

#### Laschentrag.k_summe

```python
@property
def k_summe(self) -> float
```

#### Laschentrag.hilfswerte_schreiben

```python
def hilfswerte_schreiben(self, p, w, d, f_uk, f_h) -> Wert
```


## Konstanten

- `REFERENZ_SEITE = 'SIA 265:2012, Tabelle 41, (120)'`
- `REFERENZ_MITTE = 'SIA 265:2012, Tabelle 41, (121)'`
- `REFERENZ_KLEINER = 'SIA 265:2012, Anhang A.1, (118)'`

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.verbindungen.mittel.stabduebel]]

## Gebraucht von

- [[opencivil.verbindungen.arten.laschenstoss]]

## Formeln aus diesem Modul

- [[Hilfswert eines Mittelholzes an Holz]] · `Laschentrag.hilfswerte_schreiben`
- [[Hilfswert eines Seitenholzes an Holz]] · `Laschentrag.hilfswerte_schreiben`
- [[Hilfswert zweier dicker Hölzer]] · `Laschentrag.hilfswerte_schreiben`
- [[Hilfswerte aller Scherfugen, Holz an Holz]] · `Laschentrag.hilfswerte_schreiben`
- [[Mittelholz an Holz, volle Dicke]] · `Laschentrag.hilfswerte_schreiben`
- [[Seitenholz an Holz, ab dem der Stift sich biegt]] · `Laschentrag.hilfswerte_schreiben`
- [[Seitenholz an Holz, volle Dicke]] · `Laschentrag.hilfswerte_schreiben`
- [[Verhältnis der Lochleibungsfestigkeiten zweier Hölzer]] · `Laschentrag.hilfswerte_schreiben`
