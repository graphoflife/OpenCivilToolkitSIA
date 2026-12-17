---
erzeugt: dedaa3ec073b
art: modul
tags: [modul]
---
> [!abstract] opencivil/stabwerk/eben.py
> das ebene Stabwerk in SI, und wie es eines im Raum wird.
> Paket [[opencivil.stabwerk]] · [Quelltext](../../opencivil/stabwerk/eben.py)

## VERANTWORTUNG

Was ein ebenes Balkensystem beschreibt, ohne Oberflaeche und ohne Projekt:
Knoten, Staebe, Lager und Lasten in der x-z-Ebene, in N, m und rad. Aus der
Beschreibung baut sie [[opencivil.projekt.balkensystem]]. Gerechnet wird
es als System im Raum ([[opencivil.stabwerk.eben#im_raum|im_raum]]), das in seiner x-z-Ebene liegt
([[opencivil.stabwerk.art#Konstanten|EBENE]]). Was Ebene und Raum teilen – Halt,
Arten der Lasten, Lastfall und Kombination –, steht in
[[opencivil.stabwerk.modell|modell]]. Bis 2026-12-11 hiess diese Datei
`stabwerk/modell.py`, und [[opencivil.stabwerk.eben#im_raum|im_raum]] stand in der Art.


## DIE ACHSEN DES SYSTEMS

`x` nach rechts, `z` nach oben, Drehungen im Gegenuhrzeigersinn.
Verschiebungen und Lagerkraefte sind positiv entlang dieser Achsen; eine
Lagerkraft nach oben ist positiv.


## LASTEN MIT RICHTUNG

Eine Kraftlast traegt ihre Richtung und ist positiv in Pfeilrichtung
([[opencivil.stabwerk.eben#Lastrichtung|Lastrichtung]]): «senkrecht» nach unten, wie die Schwerkraft,
«waagrecht» nach rechts, «quer» zur gestrichelten Faser des Stabs, «laengs»
vom Anfang zum Ende. Momentlasten drehen im Gegenuhrzeigersinn. Senkrechte und
waagrechte Lasten gelten je Meter Stab – oder, mit `projiziert`, je Meter
der Projektion, wie Schnee auf einem geneigten Dach.


## IN DEN RAUM

Ein Knoten `(x, z)` liegt bei `(x, 0, z)`; `EI` wird `EI_y`,
`EI_z` und `GI_T` bleiben null, und ein Linienlager quer haelt in z des
Stabs. Ein Lager haelt die Drehung um y. Eine Kraft bleibt, wohin sie
zeigt – quer heisst quer in z des Stabs –, ein Moment im
Gegenuhrzeigersinn dreht um `-y`, ebenso die Drehung eines Lagers, das
sich bewegt ([[opencivil.stabwerk.eben#Lagerverschiebung|Lagerverschiebung]]). Was die Ebene nicht kennt, bleibt
null; die [[opencivil.stabwerk.art#Konstanten|EBENE]] rechnet es nicht.

## Inhalt

### Lastrichtung

```python
class Lastrichtung(Wahl)
```

Wohin eine Kraftlast zeigt, wenn ihr Wert positiv ist.

- `SENKRECHT = 'senkrecht'`
- `WAAGRECHT = 'waagrecht'`
- `QUER = 'quer'`
- `LAENGS = 'laengs'`

#### Lastrichtung.beschriftung

```python
@property
def beschriftung(self) -> str
```

#### Lastrichtung.stabachse

```python
@property
def stabachse(self) -> Optional[str]
```

In welcher Achse des Stabs sie liegt: `x` laengs, `z` quer – zur
gestrichelten Faser. Keine, wenn sie im System liegt.

#### Lastrichtung.im_system

```python
@property
def im_system(self) -> bool
```

Ob sie in den Achsen des Systems liegt – und nicht in denen des Stabs.

#### Lastrichtung.systemvektor

```python
@property
def systemvektor(self) -> Optional[Tuple[float, float]]
```

Die Richtung `(x, z)`, wenn sie im System liegt.

### Knoten

```python
@dataclass(frozen=True)
class Knoten
```

- `name: str`
- `x: float`
- `z: float`

### Lager

```python
@dataclass(frozen=True)
class Lager
```

Ein Lager an einem Knoten – je Richtung frei, fest oder Feder.

- `name: str`
- `knoten: str`
- `x: Halt = FREI` – In N/m, wenn Feder.
- `z: Halt = FREI`
- `phi: Halt = FREI` – In Nm/rad, wenn Feder.

### Stab

```python
@dataclass(frozen=True)
class Stab
```

Eine Linie des Systems – ein Stab, der traegt, oder nur ein Linienlager.

`quer` und `laengs` sind die Linienlager: frei, fest oder eine
Bettung in N/m². Die Gelenke gelten fuer das Moment am Ende.

- `name: str`
- `a: str`
- `b: str`
- `EA: float = 0.0` – N.
- `EI: float = 0.0` – Nm².
- `traegt: bool = True`
- `gelenk_a: bool = False`
- `gelenk_b: bool = False`
- `quer: Halt = FREI`
- `laengs: Halt = FREI`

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
- `richtung: Lastrichtung = Lastrichtung.SENKRECHT`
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

Eine Last an einem Knoten, in den Achsen des Systems: N, N, Nm.

- `knoten: str`
- `Fx: float = 0.0`
- `Fz: float = 0.0`
- `M: float = 0.0`

#### Knotenlast.mal

```python
def mal(self, faktor: float) -> 'Knotenlast'
```

### Lagerverschiebung

```python
@dataclass(frozen=True)
class Lagerverschiebung
```

Ein Lager, das sich verschiebt und dreht, in den Achsen des Systems: m, m
und rad, die Drehung im Gegenuhrzeigersinn ([[opencivil.stabwerk.modell#Lagerverschiebung|modell.Lagerverschiebung]]).

- `knoten: str`
- `ux: float = 0.0`
- `uz: float = 0.0`
- `phi: float = 0.0`

#### Lagerverschiebung.mal

```python
def mal(self, faktor: float) -> 'Lagerverschiebung'
```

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

### im_raum

```python
def im_raum(system: System) -> modell.System
```

Das ebene System als eines im Raum, in der x-z-Ebene – siehe Dateikopf.

### _last_im_raum

```python
def _last_im_raum(last: Last) -> modell.Last
```

Eine Last der Ebene im Raum. Ein Moment im Gegenuhrzeigersinn dreht um
`-y` des Systems – an einem Stab um sein `y`, das in der Ebene
`-y` ist ([[opencivil.stabwerk.raumstab#achsen_eben|achsen_eben]]).


## Konstanten

- `_RICHTUNG_IM_RAUM = {Lastrichtung.SENKRECHT: modell.Richtung.SENKRECHT, Lastrichtung.WAAG…` – Je Richtung einer Kraft in der Ebene die im Raum: quer heisst dort quer in z des Stabs.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.stabwerk.modell]]

## Gebraucht von

- [[opencivil.analytisch.modell]]
- [[opencivil.projekt.aufbau.balkensystem]]
- [[opencivil.projekt.balkensystem]]
- [[opencivil.projekt.balkensystem_analytisch]]
- [[opencivil.stabwerk.art]]
- [[opencivil.stabwerk.rechnung]]
