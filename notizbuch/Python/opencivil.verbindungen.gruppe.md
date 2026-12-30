---
erzeugt: f63872bcf741
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/gruppe.py
> ein Schraubenbild: wo die Schrauben stehen und wie sie sich die Kraft teilen.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/gruppe.py)

Stabdübel sind hier dasselbe wie Schrauben.


## VERANTWORTUNG

Ein rechteckiges Bild aus Reihen und Spalten ([[opencivil.verbindungen.gruppe#Schraubenbild|Schraubenbild]]) und
die Verteilung von N, V und M auf seine Schrauben ([[opencivil.verbindungen.gruppe#Schraubenbild.kraefte|kraefte]]).


## DIE VERTEILUNG

Elastisch um den Schwerpunkt: N und V zu gleichen Teilen, M nach dem Abstand
r_i, F_i = M · r_i / Σ r². Die SIA 263 verlangt ein Gleichgewicht (6.6.3.1),
nennt aber kein Verfahren; dieses ist üblich und liegt auf der sicheren Seite
(nach Vorgabe, nicht nachgeschlagen; Benutzer, 2026-12-22).


## ACHSEN

x in Richtung von N, vom tragenden Bauteil weg, z nach oben, der Ursprung im
Schwerpunkt. Die Kräfte sind die, welche der angeschlossene Träger auf die
Schrauben ausübt: V drückt sie nach unten, in -z. M ist das Moment im Träger
an dieser Stelle, positiv mit Zug unten, wie V es am Hebelarm rechts vom
Gelenk macht. Reihen liegen übereinander, längs z, Spalten nebeneinander,
längs x.


## EINHEITEN

SI-Basis.

## Inhalt

### Schnittkraefte

```python
class Schnittkraefte(NamedTuple)
```

Was in einem Schnitt wirkt: N als Zug positiv, V und M, N und Nm.

- `N: float`
- `V: float`
- `M: float`

### Schraubenkraft

```python
class Schraubenkraft(NamedTuple)
```

Eine Schraube und was sie bekommt.

- `x: float`
- `z: float`
- `F_x: float`
- `F_z: float`

#### Schraubenkraft.F

```python
@property
def F(self) -> float
```

### Schraubenbild

```python
@dataclass(frozen=True)
class Schraubenbild
```

`reihen` Schrauben längs V im Abstand `p_1`, `spalten` längs N im Abstand `p_2`.

- `reihen: int`
- `spalten: int`
- `p_1: float`
- `p_2: float`

#### Schraubenbild.anzahl

```python
@property
def anzahl(self) -> int
```

#### Schraubenbild.hoehe

```python
@property
def hoehe(self) -> float
```

Zwischen den äussersten Reihen.

#### Schraubenbild.breite

```python
@property
def breite(self) -> float
```

Zwischen den äussersten Spalten.

#### Schraubenbild.punkte

```python
def punkte(self) -> List[Tuple[float, float]]
```

Die Orte (x, z), Spalte um Spalte von oben nach unten.

#### Schraubenbild.I_p

```python
@property
def I_p(self) -> float
```

Die Summe der Abstandsquadrate Σ r², m².

#### Schraubenbild.kraefte

```python
def kraefte(self, s: Schnittkraefte) -> List[Schraubenkraft]
```

Je Schraube ihre Kraft – siehe Dateikopf.

#### Schraubenbild.groesste

```python
def groesste(self, s: Schnittkraefte) -> Schraubenkraft
```

Die Schraube mit der grössten Kraft.


## Braucht

- [[opencivil.core.einheiten]]

## Gebraucht von

- [[opencivil.verbindungen.ankerplatte]]
- [[opencivil.verbindungen.arten.blechform]]
- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.arten.genagelt]]
- [[opencivil.verbindungen.arten.holz_an_blech]]
- [[opencivil.verbindungen.arten.holzende]]
- [[opencivil.verbindungen.arten.knotenblech]]
- [[opencivil.verbindungen.arten.profilstoss]]
- [[opencivil.verbindungen.arten.profilstoss_bild]]
- [[opencivil.verbindungen.arten.rohr]]
- [[opencivil.verbindungen.arten.stahlknoten]]
- [[opencivil.verbindungen.arten.stirnplatte]]
- [[opencivil.verbindungen.arten.traegerende]]
- [[opencivil.verbindungen.arten.winkelanschluss]]
- [[opencivil.verbindungen.bausteine]]
- [[opencivil.verbindungen.knoten]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.nachweise_holz]]
- [[opencivil.verbindungen.nachweise_nagel]]
- [[opencivil.verbindungen.nachweise_stahlknoten]]
- [[opencivil.verbindungen.stoss]]
- [[opencivil.verbindungen.stuetzenknoten]]
- [[opencivil.web.verbindungsdaten]]
