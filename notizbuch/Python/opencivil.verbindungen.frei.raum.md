---
erzeugt: 9ef2138a528e
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/frei/raum.py
> Rechnen im Raum: Punkte, Achsen eines Teils, Kräfte.
> Paket [[opencivil.verbindungen.frei]] · [Quelltext](../../opencivil/verbindungen/frei/raum.py)

## VERANTWORTUNG

Vektoren, die eigenen Achsen eines Teils ([[opencivil.verbindungen.frei.raum#Achsen|Achsen]]), Kraft und Moment um
einen Punkt ([[opencivil.verbindungen.frei.raum#Kraft|Kraft]]) und wie sich beide elastisch auf Nähte oder
Schrauben verteilen ([[opencivil.verbindungen.frei.raum#Verteilung|Verteilung]]).


## ACHSEN

Im Knoten x nach rechts, y vom Betrachter weg, z nach oben. Ein Teil ohne Neigung
und Drehung liegt längs x, sein Steg oder Blech steht in der Ansicht. `neigung`
hebt sein Ende, `drehung` schwenkt es um die Lotrechte, `rolle` dreht es um
seine eigene Achse.


## EINHEITEN

SI-Basis, Winkel in Grad.

## Inhalt

### plus

```python
def plus(*alle: Vektor) -> Vektor
```

### mal

```python
def mal(s: float, v: Vektor) -> Vektor
```

### minus

```python
def minus(a: Vektor, b: Vektor) -> Vektor
```

### punkt

```python
def punkt(a: Vektor, b: Vektor) -> float
```

### kreuz

```python
def kreuz(a: Vektor, b: Vektor) -> Vektor
```

### betrag

```python
def betrag(v: Vektor) -> float
```

### _kreis

```python
def _kreis(grad: float) -> Tuple[float, float]
```

Kosinus und Sinus, bei 90° genau null: sonst läge ein Blech einen Hauch schief.

### Achsen

```python
@dataclass(frozen=True)
class Achsen
```

Wo ein Teil anfängt und wohin seine Achsen zeigen.

- `ursprung: Vektor`
- `e: Tuple[Vektor, Vektor, Vektor]` – Längs des Teils, quer zu seinem Steg oder Blech, und in der Höhe seines Querschnitts.

#### Achsen.aus

```python
@classmethod
def aus(cls, ursprung: Vektor, neigung: float, drehung: float, rolle: float) -> 'Achsen'
```

#### Achsen.richtung

```python
def richtung(self, v: Vektor) -> Vektor
```

Ein Vektor in den Achsen des Teils, in denen des Knotens.

#### Achsen.zerlegt

```python
def zerlegt(self, v: Vektor) -> Vektor
```

Und zurück.

#### Achsen.ort

```python
def ort(self, p: Vektor) -> Vektor
```

Ein Punkt des Teils im Knoten.

#### Achsen.lokal

```python
def lokal(self, p: Vektor) -> Vektor
```

Ein Punkt des Knotens im Teil.

### Kraft

```python
@dataclass(frozen=True)
class Kraft
```

Kraft `F` und Moment `M` um den Ursprung des Knotens.

- `F: Vektor = NULL`
- `M: Vektor = NULL`

#### Kraft.am

```python
@classmethod
def am(cls, ort: Vektor, F: Vektor, M: Vektor=NULL) -> 'Kraft'
```

Was an einem Ort angreift.

#### Kraft.um

```python
def um(self, ort: Vektor) -> Vektor
```

Das Moment um einen anderen Ort.

### Strecke

```python
class Strecke(NamedTuple)
```

Ein gerades Stück Naht, oder eine Schraube: dann fallen ihre Enden zusammen.

- `von: Vektor`
- `bis: Vektor`

#### Strecke.laenge

```python
@property
def laenge(self) -> float
```

### Verteilung

```python
@dataclass(frozen=True)
class Verteilung
```

Kraft und Moment elastisch auf Nähte oder Schrauben verteilt: jedes Stück gibt in
alle Richtungen gleich nach, die Teile dazwischen gar nicht. Eine Naht zählt mit
ihrer Länge, eine Schraube mit eins.

- `strecken: Tuple[Strecke, ...]`
- `punkte: bool = False`

#### Verteilung.groesse

```python
@property
def groesse(self) -> float
```

Die ganze Länge der Nähte, oder wie viele Schrauben es sind.

#### Verteilung.mitte

```python
@property
def mitte(self) -> Vektor
```

#### Verteilung.traegheit

```python
def traegheit(self) -> Tensor
```

`∫ (r² · 1 − r rᵀ) ds` um die Mitte.

#### Verteilung.achse

```python
@property
def achse(self) -> Optional[Vektor]
```

Die Gerade, auf der alles liegt: um sie trägt nichts ein Moment – `None`, wo keine ist.

#### Verteilung.drehung

```python
def drehung(self, M: Vektor) -> Optional[Vektor]
```

`J⁻¹ · M` – `None`, wo nichts das Moment aufnimmt: eine einzelne Schraube, oder um die eigene Achse.

#### Verteilung.anteile

```python
def anteile(self, F: Vektor, M: Vektor) -> Optional[Tuple[Tuple[Vektor, Vektor], ...]]
```

Je Ende jeder Strecke ihr Ort und was dort wirkt, je Länge oder je Schraube – `M` um die Mitte.


## Konstanten

- `NULL = (0.0, 0.0, 0.0)`
- `GLEICH = 1e-06` – Ein Tausendstel Millimeter: darunter liegen zwei Punkte am selben Ort.

## Braucht

- [[opencivil.core.einheiten]]

## Gebraucht von

- [[opencivil.projekt.verbindung_frei]]
- [[opencivil.verbindungen.arten.freierknoten]]
- [[opencivil.verbindungen.arten.freierknoten_bild]]
- [[opencivil.verbindungen.frei.bausteine]]
- [[opencivil.verbindungen.frei.fugen]]
- [[opencivil.verbindungen.frei.kraftweg]]
- [[opencivil.verbindungen.frei.teile]]
- [[opencivil.verbindungen.nachweise_frei]]
