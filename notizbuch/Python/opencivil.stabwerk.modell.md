---
erzeugt: 3f7a40b39af5
art: modul
tags: [modul]
---
> [!abstract] opencivil/stabwerk/modell.py
> was gerechnet wird: das Stabwerk in SI, im Raum.
> Paket [[opencivil.stabwerk]] · [Quelltext](../../opencivil/stabwerk/modell.py)

## VERANTWORTUNG

Die Eingabe des Rechenkerns, ohne Oberflaeche und ohne Projekt: Knoten,
Staebe, Lager, Lasten, Lastfaelle und Kombinationen, alles in N, m und rad.
Gerechnet wird in [[opencivil.stabwerk.system|system]], immer im Raum. Ein
ebenes System beschreibt [[opencivil.stabwerk.eben|eben]] und wird dort zu
einem im Raum. Was beide teilen – wie eine Richtung gehalten ist
([[opencivil.stabwerk.modell#Halt|Halt]]), die Arten der Lasten, Lastfall und Kombination –, steht
hier. Bis 2026-12-11 stand dieses Modell in `stabwerk3d/modell.py` und
an dieser Stelle das ebene.


## DIE ACHSEN DES SYSTEMS

`x` und `y` waagrecht, `z` nach oben, ein Rechtssystem; Drehungen im
Rechtssinn um ihre Achse. Verschiebungen und Lagerkraefte sind positiv
entlang dieser Achsen. Liegt ein Rahmen in der x-z-Ebene, sieht man ihn wie
im 2D-Balkensystem: x nach rechts, z nach oben – `y` zeigt dann vom
Betrachter weg, und eine Drehung im Gegenuhrzeigersinn ist eine um `-y`.


## LASTEN MIT RICHTUNG

Eine Kraftlast ist positiv in ihrer Richtung ([[opencivil.stabwerk.modell#Richtung|Richtung]]):
«senkrecht» nach unten, wie die Schwerkraft, in x, y oder z des Systems,
oder laengs, quer y oder quer z in den Achsen des Stabs
([[opencivil.stabwerk.raumstab|raumstab]]). Eine Momentlast dreht im Rechtssinn um
ihre Richtung – laengs ist sie ein Torsionsmoment. Lasten in Richtungen des
Systems gelten je Meter Stab – oder, mit `projiziert`, je Meter seiner
Projektion auf die Ebene senkrecht zur Richtung, wie Schnee auf einem
geneigten Dach.


## HALT

Ein Lager haelt je Richtung fest ([[opencivil.stabwerk.modell#Konstanten|FEST]]), federnd ([[opencivil.stabwerk.modell#feder|feder]])
oder gar nicht ([[opencivil.stabwerk.modell#Konstanten|FREI]]) – dieselbe Wahl fuer die Linienlager eines
Stabs, quer und laengs ([[opencivil.stabwerk.modell#Halt|Halt]]). Eine Feder in N/m bzw. Nm/rad, eine
Bettung in N/m je m Stab. Bis 2026-10-25 war «fest» eine unendliche
Federzahl und «frei» `None`, und das System uebersetzte beides an 17
Stellen zurueck.

## Inhalt

### Halt

```python
@dataclass(frozen=True)
class Halt
```

Wie eine Richtung gehalten ist: frei, fest oder mit einer Feder – siehe Dateikopf.

- `fest: bool = False` – Ob sie sich nicht verschiebt.
- `feder: float = 0.0` – Die Steifigkeit der Feder, die sie haelt – frei und fest null.

#### Halt.frei

```python
@property
def frei(self) -> bool
```

### feder

```python
def feder(steifigkeit: float) -> Halt
```

Von einer Feder gehalten, mit dieser Steifigkeit.

### Lastart

```python
class Lastart(Wahl)
```

Was fuer eine Last auf einem Stab liegt.

- `LINIENLAST = ('linienlast', T('Linienlast'))` – Kraft je Laenge, von `wert_a` nach `wert_b` linear – gleichmaessig oder als Dreieck.
- `EINZELLAST = ('einzellast', T('Einzellast'))`
- `MOMENT = ('moment', T('Einzelmoment'))` – Ein Einzelmoment, im Gegenuhrzeigersinn.
- `LINIENMOMENT = ('linienmoment', T('Linienmoment'))` – Moment je Laenge, linear.

#### Lastart.verteilt

```python
@property
def verteilt(self) -> bool
```

#### Lastart.kraft

```python
@property
def kraft(self) -> bool
```

### Richtung

```python
class Richtung(Wahl)
```

Wohin eine Kraftlast zeigt – oder um welche Achse eine Momentlast dreht –, wenn ihr Wert positiv ist.

- `SENKRECHT = ('senkrecht', T('↓ senkrecht'))`
- `X = ('x', T('in x'))`
- `Y = ('y', T('in y'))`
- `Z = ('z', T('in z'))`
- `LAENGS = ('laengs', T('längs zum Stab'))`
- `QUER_Y = ('quer_y', T('quer, in y des Stabs'))`
- `QUER_Z = ('quer_z', T('quer, in z des Stabs'))`

#### Richtung.stabachse

```python
@property
def stabachse(self) -> Optional[str]
```

In welcher Achse des Stabs sie liegt – keine, wenn sie im System liegt.

#### Richtung.im_system

```python
@property
def im_system(self) -> bool
```

Ob sie in den Achsen des Systems liegt – und nicht in denen des Stabs.

#### Richtung.systemvektor

```python
@property
def systemvektor(self) -> Optional[Vektor]
```

Die Richtung, wenn sie im System liegt.

#### Richtung.vektor

```python
def vektor(self, achsen: Sequence[Vektor]) -> Vektor
```

Die Richtung als Einheitsvektor im System, fuer einen Stab mit den Achsen `(x, y, z)`.

#### Richtung.projektion

```python
def projektion(self, achsen: Sequence[Vektor]) -> float
```

Laenge der Projektion je Meter Stab, auf die Ebene senkrecht zu dieser
Richtung – in der Ebene `|cos α|` fuer senkrecht, `|sin α|` fuer
waagrecht.

### Knoten

```python
@dataclass(frozen=True)
class Knoten
```

- `name: str`
- `x: float`
- `y: float`
- `z: float`

### Lager

```python
@dataclass(frozen=True)
class Lager
```

Ein Lager an einem Knoten – je Richtung des Systems frei, fest oder Feder.

- `name: str`
- `knoten: str`
- `x: Halt = FREI` – In N/m, wenn Feder.
- `y: Halt = FREI`
- `z: Halt = FREI`
- `phi_x: Halt = FREI` – In Nm/rad, wenn Feder.
- `phi_y: Halt = FREI`
- `phi_z: Halt = FREI`

#### Lager.verschiebungen

```python
@property
def verschiebungen(self) -> Tuple[Halt, Halt, Halt]
```

#### Lager.drehungen

```python
@property
def drehungen(self) -> Tuple[Halt, Halt, Halt]
```

### Stab

```python
@dataclass(frozen=True)
class Stab
```

Eine Linie des Systems – ein Stab, der traegt, oder nur ein Linienlager.

`drehung` ist der Drehwinkel β seiner Achsen um x, in rad. Die
Linienlager halten laengs und quer in y und z des Stabs: frei, fest oder
eine Bettung in N/m². Ein Gelenk loest am Stabende alle drei Momente,
wie ein Kugelgelenk; mit Gelenken an beiden Enden traegt der Stab keine
Torsion ([[opencivil.stabwerk.system|system]]).

- `name: str`
- `a: str`
- `b: str`
- `EA: float = 0.0` – N.
- `EI_y: float = 0.0` – Nm² – Biegung um y, in der x-z-Ebene des Stabs.
- `EI_z: float = 0.0` – Nm² – Biegung um z, in der x-y-Ebene des Stabs.
- `GI_T: float = 0.0` – Nm² – Torsion.
- `drehung: float = 0.0`
- `traegt: bool = True`
- `gelenk_a: bool = False`
- `gelenk_b: bool = False`
- `laengs: Halt = FREI`
- `quer_y: Halt = FREI`
- `quer_z: Halt = FREI`

### Stablast

```python
@dataclass(frozen=True)
class Stablast
```

Eine Last auf einem Stab. Stellen in m ab seinem Anfang; `bis = None`
heisst bis zum Ende. Einzellast und Einzelmoment stehen bei `von`.
Werte in N/m, N, Nm oder Nm/m, positiv in ihrer Richtung.

- `stab: str`
- `art: Lastart`
- `wert_a: float`
- `wert_b: Optional[float] = None` – Am Ende des belasteten Bereichs – `None`: wie am Anfang.
- `richtung: Richtung = Richtung.SENKRECHT`
- `von: float = 0.0`
- `bis: Optional[float] = None`
- `projiziert: bool = False`

#### Stablast.mal

```python
def mal(self, faktor: float) -> 'Stablast'
```

### Knotenlast

```python
@dataclass(frozen=True)
class Knotenlast
```

Eine Last an einem Knoten, in den Achsen des Systems: N und Nm.

- `knoten: str`
- `F: Vektor = (0.0, 0.0, 0.0)`
- `M: Vektor = (0.0, 0.0, 0.0)`

#### Knotenlast.mal

```python
def mal(self, faktor: float) -> 'Knotenlast'
```

### Lagerverschiebung

```python
@dataclass(frozen=True)
class Lagerverschiebung
```

Ein Lager, das sich um `u` verschiebt und um `phi` dreht, in den
Achsen des Systems: m und rad – eine Setzung etwa. Es wirkt nur, wo das
Lager haelt: fest gibt es die Verschiebung dem Tragwerk vor, eine Feder
verschiebt ihren Fusspunkt (Benutzer, 2026-12-17: als Last in einem
Lastfall, damit jeder Fall eine eigene hat und eine Kombination sie mit
ihrem Beiwert nimmt).

- `knoten: str`
- `u: Vektor = (0.0, 0.0, 0.0)`
- `phi: Vektor = (0.0, 0.0, 0.0)`

#### Lagerverschiebung.mal

```python
def mal(self, faktor: float) -> 'Lagerverschiebung'
```

### Lastfall

```python
@dataclass
class Lastfall
```

- `name: str`
- `lasten: List[Any] = field(default_factory=list)` – Seine Lasten – im Raum ([[opencivil.stabwerk.modell#Lastfall|Last]]) oder in der Ebene ([[opencivil.stabwerk.eben|Last]]).

### Kombination

```python
@dataclass
class Kombination
```

Eine Kombination: je Lastfall ein Beiwert. Was nicht dasteht, zaehlt null.

- `name: str`
- `faktoren: Dict[str, float] = field(default_factory=dict)`
- `art: Optional[Grenzzustand] = None` – Wofuer sie gilt – `None` im Balkensystem analytisch: dort sagt sie es nicht.
- `gebildet: bool = False` – Ob sie sich aus den Einwirkungen selbst bildete – sonst ist sie von Hand.

### System

```python
@dataclass
class System
```

- `knoten: List[Knoten] = field(default_factory=list)`
- `staebe: List[Stab] = field(default_factory=list)`
- `lager: List[Lager] = field(default_factory=list)`
- `lastfaelle: List[Lastfall] = field(default_factory=list)`
- `kombinationen: List[Kombination] = field(default_factory=list)`

### kombiniert

```python
def kombiniert(lastfaelle: Sequence[Lastfall], kombination: Kombination) -> Lastfall
```

Eine Kombination als Lastfall: jede Last ihres Lastfalls mal dessen
Beiwert. So laeuft sie durch dieselbe Rechnung wie ein Lastfall – und
weil alles linear ist, ist das Ergebnis die Summe der mit ihren Beiwerten
gewichteten Lastfaelle. Eben wie raeumlich: eine Last kann `mal`.


## Konstanten

- `FREI = Halt()` – Nicht gehalten.
- `FEST = Halt(fest=True)` – Fest gehalten – eine Richtung ohne Verschiebung.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.einwirkungen.kombinationen]]
- [[opencivil.stabwerk.raum]]

## Gebraucht von

- [[opencivil.analytisch.herleitung]]
- [[opencivil.analytisch.modell]]
- [[opencivil.analytisch.rechnung]]
- [[opencivil.projekt.aufbau.balkensystem]]
- [[opencivil.projekt.aufbau.balkensystem3d]]
- [[opencivil.projekt.aufbau.balkensystem_analytisch]]
- [[opencivil.projekt.balkensystem]]
- [[opencivil.projekt.balkensystem3d]]
- [[opencivil.projekt.balkensystem_analytisch]]
- [[opencivil.projekt.staebe]]
- [[opencivil.stabwerk.art]]
- [[opencivil.stabwerk.eben]]
- [[opencivil.stabwerk.herleitung]]
- [[opencivil.stabwerk.raumstab]]
- [[opencivil.stabwerk.rechnung]]
- [[opencivil.stabwerk.system]]
- [[opencivil.stabwerk.umhuellende]]
- [[opencivil.web.analytischdaten]]
- [[opencivil.web.systemkatalog]]
