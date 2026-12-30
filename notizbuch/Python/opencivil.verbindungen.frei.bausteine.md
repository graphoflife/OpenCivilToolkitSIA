---
erzeugt: 797875986cbe
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/frei/bausteine.py
> woraus die Nachweise eines freien Knotens rechnen.
> Paket [[opencivil.verbindungen.frei]] · [Quelltext](../../opencivil/verbindungen/frei/bausteine.py)

## VERANTWORTUNG

Die Teile und Fugen mit ihrem Netz ([[opencivil.verbindungen.frei.bausteine#Freibausteine|Freibausteine]]): jeder Teil in Abschnitten,
ein Blech auch von Rand zu Rand, was davon nur aus dem Versatz zweier Bleche kommt, und
wie weit ein gedrücktes Blech frei ist. Dazu zwei Fragen an die Wände, die sich dort
berühren: auf welchen Streifen sich eine Kraft in der Ebene einer Wand ausbreitet
([[opencivil.verbindungen.frei.bausteine#streifen|streifen]]), und wie ein Blech auf einer Wand steht ([[opencivil.verbindungen.frei.bausteine#aufgesetzt|aufgesetzt]]).


## EINHEITEN

SI-Basis.

## Inhalt

### Abschnitt

```python
class Abschnitt(NamedTuple)
```

Ein Teil zwischen zwei Stellen, an denen etwas an ihm sitzt – ein Blech längs und quer gelesen.

- `teil: int`
- `gelesen: Teil` – Das Teil, seine Achse in der Richtung, in der dieser Abschnitt läuft ([[opencivil.verbindungen.frei.teile#Teil.quer|Teil.quer]]).
- `quer: bool`
- `von: float`
- `bis: float`
- `wirkt: Optional[Tuple[Schnittgroessen, Schnittgroessen]]` – An seinem Anfang und Ende – `None`, wo die Kraft zwei Wege hat.
- `halt: float` – Von welcher Stelle der Achse aus das Teil gehalten ist.

### Freibausteine

```python
@dataclass(frozen=True)
class Freibausteine
```

Der Knoten, wie ihn die Nachweise sehen.

- `teile: Tuple[Teil, ...]`
- `fugen: Tuple[Fuge, ...]`
- `netz: Netz`
- `schnitte: Schnitte`

#### Freibausteine.name

```python
def name(self, f: Fuge) -> str
```

Wie eine Fuge heisst: nach den zwei Teilen, die sie verbindet.

#### Freibausteine._lose

```python
def _lose(self, n: int) -> Optional[Tuple[int, Set[Stelle], float]]
```

Welche Seite der Fuge `n` lose ist, was dort hängt, und das Vorzeichen ihrer Kraft gegen die Summe dort.

#### Freibausteine._mitte

```python
def _mitte(self, f: Fuge, welches: int, n: Vektor) -> float
```

Wo die Wand, an der eine Fuge sitzt, in Richtung `n` ihre Mitte hat.

#### Freibausteine._aus_versatz

```python
def _aus_versatz(self, s: Kraefte, n: int, bis: Optional[float]=None) -> Vektor
```

Welches Moment die lose Seite der Fuge `n` nur darum bringt, weil ihre Wand neben
der anderen liegt – oder neben `bis`, einer Stelle in der Richtung der Fuge.

#### Freibausteine._versatz

```python
def _versatz(self, s: Kraefte, lose: Set[Stelle], immer: bool=False) -> Vektor
```

Dasselbe von allen Fugen zwischen losen Stellen, an denen etwas zieht – `immer` auch, wo es drückt.

#### Freibausteine.gezogen

```python
def gezogen(self, f: Fuge, s: Kraefte) -> bool
```

Ob an einer Fuge in beiden Teilen nichts drückt.

#### Freibausteine.moment

```python
def moment(self, f: Fuge, kraft: Kraft, s: Kraefte) -> Vektor
```

Das Moment um die Mitte einer Fuge. Um die Kante eines stehenden Blechs, um eine einzelne Reihe
Schrauben und an einer einzelnen Schraube fällt weg, was nur der Versatz gezogener Bleche bringt.

#### Freibausteine.eigenes

```python
def eigenes(self, f: Fuge, kraft: Kraft, s: Kraefte) -> Vektor
```

Das Moment um die Mitte einer Fuge ohne das, was aus dem Versatz der Wände kommt, gezogen oder gedrückt.

#### Freibausteine.abschnitte

```python
def abschnitte(self, s: Kraefte) -> List[Abschnitt]
```

Jedes Teil zwischen seinen Fugen und Enden, ein Blech auch von Rand zu Rand. Zieht N an einem
Blech, fehlt in seinem M_z, was nur aus dem Versatz gezogener Bleche kommt.

#### Freibausteine._lose_seite

```python
def _lose_seite(self, a: Abschnitt, s: Kraefte) -> Vektor
```

Was der Versatz an einem Schnitt durch `a` bringt, gerichtet, wie das hintere Stück am vorderen zieht.

#### Freibausteine._halt

```python
def _halt(self, teil: int) -> Vektor
```

Wo ein Teil gehalten ist: am Halt des Knotens, oder an der Fuge, durch die seine Kraft weitergeht.

#### Freibausteine._abschnitte

```python
def _abschnitte(self, s: Kraefte) -> List[Abschnitt]
```

Dieselben, mit allem, was das Gleichgewicht am unverformten Knoten verlangt.

#### Freibausteine._quer

```python
def _quer(self, i: int, blech: Teil, s: Kraefte) -> List[Abschnitt]
```

Ein Blech von Rand zu Rand, zwischen seinen Fugen: nur wo eine Kraft an der einen herein- und
an der andern hinausgeht. Was an seinem Ende wirkt, wirkt auf der ganzen Breite.

#### Freibausteine.lochreihen

```python
def lochreihen(self, a: Abschnitt) -> Dict[float, List[Loch]]
```

Je Stelle in einem Abschnitt die Löcher, die ein Schnitt dort trifft.

#### Freibausteine.gedrueckt

```python
def gedrueckt(self, i: int, abschnitte: Sequence[Abschnitt]) -> List[Tuple[Abschnitt, float]]
```

Je Richtung und Seite, nach der ein Blech von seinem Halt aus geht, der äusserste gedrückte Abschnitt
und wie weit er reicht: was dazwischen lose an ihm hängt, hält es nicht.

#### Freibausteine.kette

```python
def kette(self, i: int, abschnitte: Sequence[Abschnitt], s: Kraefte) -> float
```

Wie lang die gedrückten Bleche sind, die in der Ebene eines Blechs anschliessen: sie knicken mit ihm.

### druck

```python
def druck(a: Abschnitt) -> float
```

Die Kraft, die ein Blech drückte, stünde seine ganze Breite unter dem grössten Druck am Rand.

### in_einer_ebene

```python
def in_einer_ebene(a: Teil, b: Teil) -> bool
```

Ob zwei Bleche gleich gerichtet liegen, das eine auf dem andern oder vor ihm.

### Streifen

```python
class Streifen(NamedTuple)
```

Wie weit sich eine Kraft in einer Wand ausgebreitet hat, dort, wo die letzte Schraube oder Naht sie abgibt.

- `w: float` – Wie breit das Bild der Schrauben oder Nähte quer zur Kraft ist.
- `l: float` – Und wie lang in ihrer Richtung.
- `b: float` – Der Streifen, höchstens so breit wie die Wand dort.
- `n: int` – Wie viele Löcher in ihm liegen.
- `e: float` – Vom letzten Loch bis zum Rand, gegen den die Kraft drückt.
- `kurz: bool` – Ob das Bild so kurz ist, dass [[opencivil.verbindungen.frei.bausteine#Konstanten|NEBEN_DER_SCHRAUBE]] gilt statt der 30°.

### streifen

```python
def streifen(f: Fuge, welches: int, teil: Teil, w: Wand, r: Vektor, neben: Vektor) -> Streifen
```

Der Streifen einer Kraft in Richtung `r`, die an `w` angreift: sie kommt von der Gegenseite her.

### flach

```python
def flach(teile: Sequence[Teil], f: Fuge) -> List[Tuple[int, Wand]]
```

Die Wände, in deren Ebene eine Fuge ihre Kraft abgibt, je mit der Seite der Fuge:
beide bei Schrauben, und bei Nähten dort, wo das erste Teil ein Blech ist und flach aufliegt.

### stumpf

```python
def stumpf(teile: Sequence[Teil], f: Naht) -> bool
```

Ob ein Blech am Rand eines anderen anschliesst, das in derselben Ebene liegt.

### Aufgesetzt

```python
class Aufgesetzt(NamedTuple)
```

Ein Blech, das mit einer Kante auf einer Wand steht.

- `wand: Wand`
- `n: Vektor` – Aus der Wand hinaus.
- `s: Vektor` – Längs der Kante.
- `l: float`
- `t: float` – Wie lang die Kante anliegt und wie dick das Blech ist.
- `laengs: bool` – Ob die Kante längs des zweiten Teils läuft.
- `x: float` – Wo ihre Mitte längs des zweiten Teils liegt.
- `neben: float` – Wie weit sie neben der Mitte der Wand steht.

### aufgesetzt

```python
def aufgesetzt(teile: Sequence[Teil], f: Naht) -> Optional[Aufgesetzt]
```

Wie das erste Teil auf dem zweiten steht – `None`, wo es flach aufliegt oder kein Blech ist.


## Konstanten

- `AUSBREITUNG = math.tan(math.radians(30.0))` – Eine Kraft breitet sich in einem Blech unter 30° nach beiden Seiten aus (nach Vorgabe).
- `NEBEN_DER_SCHRAUBE = 1.5` – Mindestens so weit reicht der Streifen neben die äusserste Schraube, in d_0 (nach Vorgabe): so viel Rand braucht sie auch für ihre volle Lochleibung. Eine einzelne hätte sonst gar keinen Streifen.
- `GERADE = 0.9998` – Ab hier zeigen zwei Richtungen dorthin, wohin sie sollen: gut 1° daneben.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.verbindungen.frei.fugen]]
- [[opencivil.verbindungen.frei.kraftweg]]
- [[opencivil.verbindungen.frei.raum]]
- [[opencivil.verbindungen.frei.teile]]

## Gebraucht von

- [[opencivil.verbindungen.arten.freierknoten]]
- [[opencivil.verbindungen.arten.freierknoten_bild]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.nachweise_frei]]
