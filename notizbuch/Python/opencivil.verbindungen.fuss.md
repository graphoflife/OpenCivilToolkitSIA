---
erzeugt: 511fde5e5684
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/fuss.py
> woraus der Fuss einer Stahlstütze auf Beton für seine Nachweise besteht.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/fuss.py)

## VERANTWORTUNG

Die Fläche, die unter der Fussplatte wirklich drückt ([[opencivil.verbindungen.fuss#Aufstand|Aufstand]]), und
die Knagge darunter ([[opencivil.verbindungen.fuss#Knagge|Knagge]]), je mit dem, was ein Nachweis
([[opencivil.verbindungen.nachweise_fuss|.nachweise_fuss]]) davon liest.


## DIE WIRKSAME FLÄCHE (nach Vorgabe, nicht nachgeschlagen)

Eine Platte ist nicht starr: neben Flansch und Steg biegt sie sich weg. Sie
drückt nur so weit, wie sie als Kragarm elastisch hält,
`f · c²/2 = t²/6 · f_yd`, also `c = t · √(f_yd/(3 f))`
([[opencivil.verbindungen.fuss#ueberstand|ueberstand]]). Wirksam sind Flansche und Steg, ringsum um c breiter,
aber nie über die Platte hinaus und nie doppelt. SIA 263 nennt für
Fussplatten keine Regel. Dieselbe Überlegung gilt am Flansch der Knagge.


## NEBEN DER MITTE

Eine Knagge gibt V tiefer ab, als es ankommt; das Moment daraus nimmt N auf,
indem es um e = M/N neben die Mitte rückt. Dann drückt nur der Teil der
wirksamen Fläche, dessen Schwerpunkt dort liegt: am anderen Rand fällt ein
Streifen weg ([[opencivil.verbindungen.fuss#Aufstand.ohne_pressung|Aufstand.ohne_pressung]]). Das ist ein Zustand im
Gleichgewicht, ohne Anker.


## EINHEITEN

SI-Basis.

## Inhalt

### ueberstand

```python
def ueberstand(t: float, f_yd: float, f: float) -> float
```

Wie weit ein Blech der Dicke `t` neben seiner Stütze die Pressung `f` elastisch hält.

### Streifen

```python
class Streifen(NamedTuple)
```

Der Streifen am Rand, der nicht drückt.

- `breite: float` – Wie lang der Rand ist, an dem er liegt.
- `hoehe: float` – Wie weit die wirksame Fläche in der Richtung des Moments reicht.
- `delta: float`

### Aufstand

```python
@dataclass(frozen=True)
class Aufstand
```

Die wirksame Fläche eines I-Profils: zwei Flanschstreifen, dazwischen der Stegstreifen.

- `b_f: float` – Länge eines Flanschstreifens.
- `d_f: float` – Seine Tiefe, in der Richtung des Stegs.
- `b_s: float` – Breite des Stegstreifens.
- `l_s: float` – Seine Länge zwischen den Flanschstreifen.

#### Aufstand.A

```python
@property
def A(self) -> float
```

#### Aufstand.ohne_pressung

```python
def ohne_pressung(self, e: float, laengs: bool) -> Optional[Streifen]
```

Der Streifen, ohne den der Schwerpunkt um `e` neben der Mitte liegt,
`laengs` des Stegs oder quer dazu – `None`, wo er breiter wäre
als der Flanschstreifen: das hielten nur noch Anker.

### Naht

```python
@dataclass(frozen=True)
class Naht
```

Eine Kehlnaht rings um ein I-Profil.

- `profil: Profil`

#### Naht.mm

```python
def mm(self, mass: str) -> float
```

#### Naht.umfang

```python
@property
def umfang(self) -> float
```

#### Naht.am_steg

```python
@property
def am_steg(self) -> float
```

Beidseits des Stegs, wo er gerade ist.

#### Naht.am_flansch

```python
@property
def am_flansch(self) -> float
```

An einem Flansch, aussen und innen.

### Knagge

```python
@dataclass(frozen=True)
class Knagge
```

Ein Stück I-Profil unter der Fussplatte, sein Steg in der Richtung von V.

- `profil: Profil`
- `h_n: float` – Wie tief sie im Beton steckt – der Mörtel darüber zählt nicht.
- `z: float` – Von der Unterkante der Fussplatte zur Mitte der Pressung.
- `b_eff: float` – Wie breit ihr Flansch drückt.
- `f: float` – Was Beton und Verguss vor ihr tragen.

### Fuss

```python
@dataclass(frozen=True)
class Fuss
```

Die Bausteine eines Stützenfusses – ohne Knagge hält die Reibung V.

- `aufstand: Aufstand`
- `f: float` – Was Mörtel und Beton unter der Platte tragen.
- `laengs: bool` – Ob V längs des Stegs wirkt – sonst längs der Flansche.
- `kontakt: bool` – Ob der Druck über Kontakt in die Platte geht, nicht über die Naht.
- `naht: Naht`
- `knagge: Optional[Knagge] = None`

#### Fuss.traegt

```python
def traegt(self, A: float) -> float
```

Was die Fläche `A` der Platte auf den Mörtel bringt.

#### Fuss.l_V

```python
@property
def l_V(self) -> float
```

Die Länge der Naht an der Stütze, die in der Richtung von V liegt.

### Fusswirkung

```python
class Fusswirkung(NamedTuple)
```

Was eine Kombination an der Unterkante der Fussplatte bewirkt, N als Zug positiv.

- `N: float`
- `V: float`
- `M: float` – Aus der Knagge, V · z – null, wo die Reibung V hält.


## Braucht

- [[opencivil.stahlprofile.tabelle]]

## Gebraucht von

- [[opencivil.verbindungen.arten.ankerplatte]]
- [[opencivil.verbindungen.arten.holzstuetze]]
- [[opencivil.verbindungen.arten.stahlauflager]]
- [[opencivil.verbindungen.arten.stuetzenfuss]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.einspannung]]
- [[opencivil.verbindungen.nachweise_fuss]]
