---
erzeugt: bb48c2cffb5f
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/frei/teile.py
> die Stäbe und Bleche eines freien Knotens.
> Paket [[opencivil.verbindungen.frei]] · [Quelltext](../../opencivil/verbindungen/frei/teile.py)

## VERANTWORTUNG

Ein [[opencivil.verbindungen.frei.teile#Teil|Teil]] ist gerade: ein I-Profil, ein Rechteckrohr oder ein Blech, mit
seinen Achsen im Raum. Es besteht aus Wänden ([[opencivil.verbindungen.frei.teile#Wand|Wand]]), jede ein flacher
Quader: an ihnen liegen die Nähte an, durch sie gehen die Schrauben. Dazu, was sein
Querschnitt elastisch hergibt ([[opencivil.verbindungen.frei.teile#Querschnitt|Querschnitt]]), auch mit Löchern.


## ACHSEN DES QUERSCHNITTS

z in der Höhe des Profils oder der Breite des Blechs, y quer zum Steg oder zum
Blech; null in der Mitte.


## NACH VORGABE, NICHT NACHGESCHLAGEN

Die Schubspannung gleichmässig in der Schubfläche, bei einem Blech im ganzen
Querschnitt. Verdrehen nach St. Venant, ohne Wölbung: offene Profile aus ihren
Blechen, die Ausrundung zählt nicht mit.


## EINHEITEN

SI-Basis; die Masse der Profile kommen in mm.

## Inhalt

### Teilart

```python
class Teilart(Wahl)
```

Woraus ein Teil ist.

- `STAB = ('stab', beschriftung(T('Stab')), T('Ein I-Profil oder ein Rechteckro…`
- `BLECH = ('blech', beschriftung(T('Blech')), T('Ein rechteckiges Blech'))`

### Teilende

```python
class Teilende(Wahl)
```

Eines der beiden Enden eines Teils.

- `ANFANG = ('anfang', beschriftung(T('Anfang')), T('Wo sein Punkt x, y, z liegt'…`
- `ENDE = ('ende', beschriftung(T('Ende')), T('Das andere Ende'))`

### Kante

```python
class Kante(Wahl)
```

Wo an einem Teil eine Naht läuft.

- `ANFANG = ('anfang', beschriftung(T('Anfang')), T('Rings um das Ende, an dem se…`
- `ENDE = ('ende', beschriftung(T('Ende')), T('Rings um das andere Ende'))`
- `OBEN = ('oben', beschriftung(T('Oben')), T('Längs, an der oberen Kante eines…`
- `UNTEN = ('unten', beschriftung(T('Unten')), T('Längs, an der unteren Kante ei…`

### Wand

```python
@dataclass(frozen=True)
class Wand
```

Ein flacher Quader längs des Teils: ein Steg, ein Flansch, ein Blech.

- `name: str`
- `y: float`
- `z: float` – Seine Mitte im Querschnitt.
- `b_y: float`
- `b_z: float` – Wie breit er in jeder Richtung ist – die kleinere ist seine Dicke.
- `steg: bool = False` – Ob es der Steg eines I-Profils ist.

#### Wand.quer

```python
@property
def quer(self) -> int
```

In welcher Richtung er dick ist: 1 für y, 2 für z.

#### Wand.t

```python
@property
def t(self) -> float
```

#### Wand.breite

```python
@property
def breite(self) -> float
```

### Loch

```python
class Loch(NamedTuple)
```

Eine Bohrung im Querschnitt: ihre Mitte, in welcher Richtung sie geht, wie dick die Wand und sie selbst ist.

- `y: float`
- `z: float`
- `quer: int`
- `t: float`
- `d_0: float`

### Querschnitt

```python
@dataclass(frozen=True)
class Querschnitt
```

Was der Querschnitt eines Teils elastisch hergibt, m² und m³.

- `A: float`
- `W_y: float` – Gegen Biegung in der Höhe des Querschnitts.
- `W_z: float`
- `A_vy: float`
- `A_vz: float`
- `W_T: float` – Gegen Verdrehen: Moment durch Schubspannung.
- `s_y: float = 0.0`
- `s_z: float = 0.0` – Wo seine Schwerachse liegt: Löcher auf einer Seite rücken sie von der Mitte weg.

#### Querschnitt.um_die_achse

```python
def um_die_achse(self, s: 'Schnittgroessen') -> 'Schnittgroessen'
```

Schnittgrössen um die Mitte des vollen Querschnitts, um seine eigene Schwerachse.

#### Querschnitt.spannungen

```python
def spannungen(self, s: 'Schnittgroessen') -> Tuple[float, float]
```

Die grösste Längs- und die grösste Schubspannung, als träfen sie sich – `s` gilt um die Achse.

### Schnittgroessen

```python
class Schnittgroessen(NamedTuple)
```

Was in einem Schnitt wirkt, in den Achsen des Teils: was das hintere Stück am vorderen zieht.

- `N: float`
- `V_y: float`
- `V_z: float`
- `M_x: float`
- `M_y: float`
- `M_z: float`

### Teil

```python
@dataclass(frozen=True)
class Teil
```

Ein gerades Stück aus einem Profil oder Blech.

- `kennung: str`
- `name: str`
- `achsen: Achsen`
- `l: float`
- `profil: Optional[Profil] = None`
- `b: float = 0.0`
- `t: float = 0.0` – Breite und Dicke eines Blechs.
- `waende: Tuple[Wand, ...] = field(init=False, compare=False)`

#### Teil.stoff

```python
@property
def stoff(self) -> str
```

Die Rolle seines Stahls.

#### Teil.offen

```python
@property
def offen(self) -> bool
```

Ob es ein I-Profil ist.

#### Teil.mass

```python
def mass(self, zeichen: str) -> float
```

Ein Mass des Profils, m.

#### Teil.grenzen

```python
@property
def grenzen(self) -> Tuple[float, float]
```

Wie breit und wie hoch der Querschnitt ist.

#### Teil.quer

```python
def quer(self) -> 'Teil'
```

Dasselbe Blech, um 90° anders gelesen: seine Achse läuft vom unteren zum oberen Rand.

#### Teil.linien

```python
def linien(self, kante: Kante) -> List[Tuple[Strecke, float]]
```

Je Linie, an der eine Naht laufen kann, sie im Knoten und wie dick das Teil dort ist.

#### Teil._umriss

```python
def _umriss(self) -> List[Tuple[Tuple[float, float], Tuple[float, float], float]]
```

Die Linien rings um ein Ende, (y, z) von, bis, und die Dicke der Wand daran.

#### Teil.querschnitt

```python
def querschnitt(self, stoff: object, f_y: float, tau_y: float, E: float, loecher: Sequence[Loch]=()) -> Querschnitt
```

Elastisch, abzüglich der `loecher`, die ein Schnitt trifft, um die Achse, die dann bleibt –
`stoff` sein Stahl, Festigkeiten in Pa.

#### Teil._schubflaeche

```python
def _schubflaeche(self, A: float, richtung: str, f_y: float, tau_y: float, E: float) -> float
```

Die Schubfläche, um so viel kleiner, wie die Wand vorher beult.

#### Teil.klasse

```python
def klasse(self, stoff: object, s: Schnittgroessen, f_yd: float, eps: float) -> int
```

Die Querschnittsklasse eines Profils unter N und M – Festigkeit in Pa.

#### Teil.schnittgroessen

```python
def schnittgroessen(self, x: float, kraft: Any) -> Schnittgroessen
```

Eine Kraft im Knoten als Schnittgrössen an der Stelle `x`: Zug positiv, M_y zieht unten.

#### Teil.aeussere

```python
def aeussere(self, ende: Teilende, s: Schnittgroessen) -> Tuple[Vektor, Vektor]
```

Umgekehrt: Schnittgrössen an einem Ende als Kraft und Moment, die am Teil angreifen.


## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.querschnitt.biegung]]
- [[opencivil.querschnitt.zugseite]]
- [[opencivil.stahlbau.schub]]
- [[opencivil.stahlbau.widerstand]]
- [[opencivil.stahlprofile.formen]]
- [[opencivil.stahlprofile.lage]]
- [[opencivil.stahlprofile.tabelle]]
- [[opencivil.verbindungen.frei.raum]]
- [[opencivil.verbindungen.stuetzenknoten]]

## Gebraucht von

- [[opencivil.projekt.verbindung_frei]]
- [[opencivil.verbindungen.arten.freierknoten]]
- [[opencivil.verbindungen.arten.freierknoten_bild]]
- [[opencivil.verbindungen.frei.bausteine]]
- [[opencivil.verbindungen.frei.fugen]]
- [[opencivil.verbindungen.frei.kraftweg]]
- [[opencivil.verbindungen.nachweise_frei]]
- [[opencivil.web.verbindungsdaten]]
