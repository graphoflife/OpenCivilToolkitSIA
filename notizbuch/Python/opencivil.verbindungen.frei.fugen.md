---
erzeugt: 76cdc9b77387
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/frei/fugen.py
> was die Teile eines freien Knotens zusammenhält.
> Paket [[opencivil.verbindungen.frei]] · [Quelltext](../../opencivil/verbindungen/frei/fugen.py)

## VERANTWORTUNG

Eine Fuge verbindet zwei Teile, mit Kehlnähten ([[opencivil.verbindungen.frei.fugen#Naht|Naht]]) oder mit Schrauben
([[opencivil.verbindungen.frei.fugen#Schraubengruppe|Schraubengruppe]]). Wo sie wirklich ist, folgt aus der Lage der Teile:

- eine Naht läuft an den gewählten Kanten des ersten Teils, und nur, wo dort das
  zweite anliegt ([[opencivil.verbindungen.frei.fugen#naht|naht]]);
- eine Schraube geht durch die Wand des ersten Teils und durch die des zweiten,
  die an ihr anliegt ([[opencivil.verbindungen.frei.fugen#schraubengruppe|schraubengruppe]]).

Berühren sich die Teile dort nicht, gibt es die Fuge nicht, und sie sagt, warum.


## EINHEITEN

SI-Basis.

## Inhalt

### Fugenart

```python
class Fugenart(Wahl)
```

Womit eine Fuge hält.

- `NAHT = ('naht', beschriftung(T('Naht')), T('Kehlnähte an den Kanten eines Te…`
- `SCHRAUBEN = ('schrauben', beschriftung(T('Schrauben')), T('Schrauben durch beide …`

### Bohrung

```python
class Bohrung(Wahl)
```

In welcher Richtung die Schrauben durch das erste Teil gehen.

- `QUER = ('quer', beschriftung(T('Durch Steg oder Blech')), T('Quer zum Steg e…`
- `HOCH = ('hoch', beschriftung(T('Durch einen Flansch')), T('In der Höhe des P…`

### bis_rand

```python
def bis_rand(teil: Teil, w: Wand, ort: Vektor, r: Vektor) -> float
```

Wie weit es in der Ebene einer Wand von `ort` in Richtung `r` bis zu ihrem Rand ist.

### Anlage

```python
class Anlage(NamedTuple)
```

Ein Stück einer Linie, an dem ein Teil anliegt.

- `strecke: Strecke`
- `wand: Wand`
- `seite: int` – Welche Fläche der Wand es ist: 0 ihr Ende, sonst quer dazu in y (1) oder z (2).

### Naht

```python
@dataclass(frozen=True)
class Naht
```

Die Kehlnähte zwischen zwei Teilen.

- `teile: Tuple[int, int]`
- `a: float`
- `anlagen: Tuple[Anlage, ...]`
- `dicken: Tuple[float, ...]` – Je Anlage, wie dick das erste Teil dort ist.
- `raster: Tuple[Vektor, Vektor]` – Längs des ersten Teils und quer dazu, in seiner Ebene.
- `ganz: bool = True` – Ob das erste Teil mit jeder gewählten Kante ganz anliegt.

#### Naht.verteilung

```python
@property
def verteilung(self) -> Verteilung
```

#### Naht.orte

```python
@property
def orte(self) -> Tuple[Vektor, ...]
```

Die Enden aller Nähte.

### Schraubengruppe

```python
@dataclass(frozen=True)
class Schraubengruppe
```

Die Schrauben zwischen zwei Teilen.

- `teile: Tuple[int, int]`
- `schraube: Schraube`
- `orte: Tuple[Vektor, ...]` – Wo sie die Fläche zwischen beiden Teilen treffen.
- `achse: Vektor` – Ihre Richtung, vom zweiten Teil zum ersten: so zieht das erste an ihnen.
- `waende: Tuple[Wand, Wand]`
- `p: Optional[float]` – Der kleinste Abstand zweier Schrauben – `None` bei einer einzigen.
- `raster: Tuple[Vektor, Vektor]` – Die Richtungen ihres Bilds: längs des ersten Teils und quer dazu.

#### Schraubengruppe.verteilung

```python
@property
def verteilung(self) -> Verteilung
```

#### Schraubengruppe.loecher

```python
def loecher(self, welches: int, teil: Teil) -> List[Tuple[float, Loch]]
```

Je Schraube, wo sie in einem der beiden Teile längs sitzt und was sie ihm nimmt.

#### Schraubengruppe.rand

```python
def rand(self, welches: int, teil: Teil) -> float
```

Der kleinste Abstand zu einem Rand der Wand.

#### Schraubengruppe.abstand

```python
def abstand(self, richtung: int) -> Optional[float]
```

Der kleinste Abstand zweier Schrauben in einer Richtung des Rasters – `None`, wo keine zweite steht.

### _ausschnitt

```python
def _ausschnitt(teil: Teil, w: Wand, s: Strecke) -> Optional[Anlage]
```

Wo eine Linie an einer Wand liegt – `None`, wo sie sie nicht berührt oder in ihr steckt.

### naht

```python
def naht(teile: Sequence[Teil], paar: Tuple[int, int], kanten: Sequence[Kante], a: float) -> Union[Naht, str]
```

Die Naht an den `kanten` des ersten Teils – oder ein Satz, warum es keine gibt.

### _treffer

```python
def _treffer(teil: Teil, ort: Vektor, achse: Vektor) -> List[Tuple[Wand, float, float]]
```

Durch welche Wände eine Bohrung geht: je Wand, wo entlang der Bohrung sie anfängt und aufhört.

### schraubengruppe

```python
def schraubengruppe(teile: Sequence[Teil], paar: Tuple[int, int], s: Schraube, bohrung: Bohrung, *, x: float, neben: float, reihen: int, spalten: int, p_1: float, p_2: float) -> Union[Schraubengruppe, str]
```

Schrauben durch das erste Teil und das zweite, das an ihm anliegt: ihre Mitte `x`
längs und `neben` der Achse des ersten, `reihen` längs, `spalten` quer dazu –
oder ein Satz, warum es sie nicht gibt.

### zu_nah

```python
def zu_nah(g: Schraubengruppe, teile: Sequence[Teil]) -> List[str]
```

Wo die Schrauben unter den Mindestabständen der Tabelle 17 stehen, je ein Satz.

### normal

```python
def normal(teile: Sequence[Teil], f: Fuge) -> Vektor
```

Die Richtung, in der das erste Teil vom zweiten weg zieht.

### aus_der_flaeche

```python
def aus_der_flaeche(teile: Sequence[Teil], f: Naht, x: Anlage) -> Vektor
```

Wohin die Fläche zeigt, an der eine Naht anliegt: aus dem zweiten Teil hinaus.


## Konstanten

- `LUFT = 0.0005` – So weit dürfen zwei Teile auseinander liegen, die sich berühren sollen, m.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.verbindungen.frei.raum]]
- [[opencivil.verbindungen.frei.teile]]
- [[opencivil.verbindungen.mittel.kehlnaht]]
- [[opencivil.verbindungen.mittel.schraube]]

## Gebraucht von

- [[opencivil.projekt.verbindung_frei]]
- [[opencivil.verbindungen.arten.freierknoten]]
- [[opencivil.verbindungen.arten.freierknoten_bild]]
- [[opencivil.verbindungen.frei.bausteine]]
- [[opencivil.verbindungen.frei.kraftweg]]
- [[opencivil.verbindungen.nachweise_frei]]
- [[opencivil.web.verbindungsdaten]]
