---
erzeugt: 5d573ad3916b
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/frei/kraftweg.py
> welchen Weg die Kraft durch einen freien Knoten nimmt.
> Paket [[opencivil.verbindungen.frei]] · [Quelltext](../../opencivil/verbindungen/frei/kraftweg.py)

## VERANTWORTUNG

Der Knoten als Netz: jedes Teil ist an den Stellen, wo eine Fuge sitzt oder eine
Kraft angreift, in Stücke geteilt, und jede Fuge verbindet zwei Stellen. Ein Ende
eines Teils ist gehalten.


## WANN DER WEG EINDEUTIG IST

Schneidet man eine Fuge oder ein Stück durch und der Knoten zerfällt, muss durch den
Schnitt genau das, was auf der losen Seite angreift: das sagt das Gleichgewicht
allein. Hält er danach noch zusammen, gibt es einen zweiten Weg, und wie sich die
Kraft teilt, hängt von den Steifigkeiten ab. Dann ist hier `None`, und der Nachweis
bleibt offen.


## NACH VORGABE, NICHT NACHGESCHLAGEN

Eine Fuge greift an jedem ihrer Teile in einem Punkt an, in ihrer Mitte. Vor und
nach ihr rechnet das Teil mit der ganzen Kraft.


## EINHEITEN

SI-Basis.

## Inhalt

### Stueck

```python
class Stueck(NamedTuple)
```

Ein Teil zwischen zwei Stellen, an denen etwas an ihm sitzt.

- `teil: int`
- `nummer: int`
- `von: float`
- `bis: float`

### Netz

```python
class Netz
```

Die Stellen eines Knotens und was sie verbindet.

#### Netz._x

```python
def _x(self, f: Fuge, welches: int) -> float
```

Wo eine Fuge längs eines ihrer Teile sitzt.

#### Netz.an

```python
def an(self, f: Fuge, welches: int) -> Stelle
```

#### Netz.am_ende

```python
def am_ende(self, teil: int, ende: Teilende) -> Stelle
```

#### Netz.erreichbar

```python
def erreichbar(self, ohne: Optional[int]=None) -> Set[Stelle]
```

Was mit dem gehaltenen Ende zusammenhängt – `ohne` eine Fuge oder ein Stück, der Reihe nach gezählt.

#### Netz.lose

```python
def lose(self) -> List[int]
```

Teile, die an nichts hängen, was gehalten ist.

#### Netz.schnitte

```python
def schnitte(self) -> 'Schnitte'
```

Je Fuge und je Stück, welche Stellen ein Schnitt dort löst – `None`, wo der Knoten zusammenhält.

### Schnitte

```python
class Schnitte(NamedTuple)
```

Je Fuge und je Stück: ob sein Anfang auf der losen Seite liegt, und was dort alles hängt.

- `fugen: Tuple[Optional[Tuple[bool, Set[Stelle]]], ...]`
- `stuecke: Tuple[Optional[Tuple[bool, Set[Stelle]]], ...]`

### Kraefte

```python
class Kraefte(NamedTuple)
```

Was eine Kombination im Knoten bewirkt.

- `fugen: Tuple[Optional[Kraft], ...]` – Je Fuge, was ihr erstes Teil am zweiten zieht – `None`, wo der Weg nicht eindeutig ist.
- `stuecke: Tuple[Optional[Tuple[Schnittgroessen, Schnittgroessen]], ...]` – Je Stück eines Teils die Schnittgrössen an seinem Anfang und Ende.
- `halt: Kraft` – Was das gehaltene Ende abgibt, das Moment um diesen Punkt.
- `wirkt: bool`

#### Kraefte.groesste

```python
@property
def groesste(self) -> float
```

Die grösste Kraft, die durch eine Fuge geht.

### kraefte

```python
def kraefte(netz: Netz, schnitte: Schnitte, lasten: Sequence[Tuple[Stelle, Kraft]]) -> Kraefte
```

Das Gleichgewicht der losen Seite an jedem Schnitt.


## Konstanten

- `Stelle = Tuple[int, int]` – Eine Stelle: welches Teil und die wievielte an ihm.

## Braucht

- [[opencivil.verbindungen.frei.fugen]]
- [[opencivil.verbindungen.frei.raum]]
- [[opencivil.verbindungen.frei.teile]]

## Gebraucht von

- [[opencivil.verbindungen.arten.freierknoten]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.frei.bausteine]]
- [[opencivil.verbindungen.nachweise_frei]]
