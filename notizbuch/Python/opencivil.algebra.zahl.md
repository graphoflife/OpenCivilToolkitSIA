---
erzeugt: f23b58ac50fc
art: modul
tags: [modul]
---
> [!abstract] opencivil/algebra/zahl.py
> exakte Zahlen: Brueche und Quadratwurzeln.
> Paket [[opencivil.algebra]] · [Quelltext](../../opencivil/algebra/zahl.py)

## VERANTWORTUNG

Die Knoten des Balkensystems analytisch liegen auf Bruechen von L; ein
schraeger Stab ist darum √(Δx² + Δz²) lang, unter 45° √2·L, und sein Sinus
ist 1/√2. Eine [[opencivil.algebra.zahl#Zahl|Zahl]] ist eine Summe von Bruechen mal Wurzeln
quadratfreier ganzer Zahlen, etwa `3/2 + √2/4`: + − × ÷ gehen damit
genau, und das Vorzeichen ist sicher ([[opencivil.algebra.zahl#vorzeichen|vorzeichen]]).


## EIN BRUCH BLEIBT EIN BRUCH

Was rational ist, ist ein `Fraction` oder, wo es ganz
ist, ein `int` – nie eine Zahl: eine Zahl traegt immer eine Wurzel. So
rechnet ein System ohne schraege Staebe mit Bruechen allein, meist mit
ganzen Zahlen, und die rechnet Python zwanzigmal schneller als einen Bruch.
Gleiche Werte sind gleich, wie immer sie entstanden sind: ``2 \=\=
Fraction(2)``. Ein [[opencivil.algebra.zahl#Konstanten|Koeffizient]] ist eines der drei; eine Kommazahl
nie, auch nicht als Eingabe ([[opencivil.algebra.zahl#koeffizient|koeffizient]]). Geteilt wird darum nur
mit [[opencivil.algebra.zahl#geteilt|geteilt]] – `1 / 2` gaebe eine Kommazahl.


## UNTER DER WURZEL

steht eine quadratfreie ganze Zahl: √12 ist 2·√3, und √6·√10 = 2·√15.


## KEHRWERT UND VORZEICHEN

Beide ueber die Konjugierten. Die Zahlen unter den Wurzeln werden dafuer
nicht in Primzahlen zerlegt, nur in teilerfremde Bausteine
([[opencivil.algebra.zahl#_bausteine|_bausteine]]): aus √6 und √10 werden 2, 3 und 5. Zu einem Baustein
b kehrt die Konjugierte das Vorzeichen jedes Glieds, unter dessen Wurzel b
steht; malgenommen mit ihr faellt b weg, denn (a + c·√b)·(a − c·√b) =
a² − c²·b. Nach allen Bausteinen bleibt ein Bruch, und der Kehrwert ist
das Produkt der Konjugierten durch ihn.

Das Vorzeichen von a + c·√b, a und c ohne b: haben a und c dasselbe, ist
es das; sonst entscheidet a² − c²·b, rekursiv. Vorher die Kommazahl: liegt
sie weit genug von null, steht es schon fest.

## Inhalt

### Zahl

```python
class Zahl
```

`Σ c·√m` – je Glied ein Bruch `c` ungleich null vor einer
quadratfreien Zahl `m`, nach `m` geordnet, mindestens ein `m > 1`.
Sie entsteht aus [[opencivil.algebra.zahl#wurzel|wurzel]] und beim Rechnen; was dabei rational
wird, ist ein Bruch.

#### Zahl.kehrwert

```python
def kehrwert(self) -> 'Koeffizient'
```

`1/x` – das Produkt der Konjugierten durch den Bruch, der mit ihnen bleibt.

#### Zahl._konjugiert

```python
def _konjugiert(self, b: int) -> 'Zahl'
```

Dieselbe Zahl, das Vorzeichen jedes Glieds mit `b` unter der Wurzel gekehrt.

### koeffizient

```python
def koeffizient(x) -> Koeffizient
```

`x` als Koeffizient: ein ganzer Bruch als `int`. Eine Kommazahl
nicht – genau rechnet nur, was genau gegeben ist.

### geteilt

```python
def geteilt(a: Koeffizient, b: Koeffizient) -> Koeffizient
```

`a/b` genau: ganz, wo es aufgeht, sonst ein Bruch oder eine Zahl – nie eine Kommazahl.

### wurzel

```python
def wurzel(x) -> Koeffizient
```

`√x` eines Bruchs `x ≥ 0` – ein Bruch, wo sie aufgeht: √(9/4) = 3/2, √(1/2) = √2/2.

### vorzeichen

```python
def vorzeichen(x: Koeffizient) -> int
```

−1, 0 oder 1 – genau, auch mit Wurzeln.

### _vorzeichen_genaehert

```python
def _vorzeichen_genaehert(x: Zahl) -> int
```

Das Vorzeichen der Kommazahl, wo die Rundung es nicht kippen kann – 0
sonst. Jedes Glied ist auf rund 3·10⁻¹⁶ seines Betrags genau, die Summe
(`fsum`) noch genauer; ein Milliardstel der Summe der Betraege ist
weit darueber.

### _glieder

```python
def _glieder(x) -> Optional[Tuple[Glied, ...]]
```

Die Glieder eines Koeffizienten oder einer ganzen Zahl – None fuer alles andere.

### _aus

```python
def _aus(glieder: Dict[int, Fraction]) -> Koeffizient
```

Aus Wurzel → Bruch: ein Bruch oder eine ganze Zahl, wo keine Wurzel bleibt, sonst eine [[opencivil.algebra.zahl#Zahl|Zahl]].

### _bausteine

```python
def _bausteine(zahlen: Iterable[int]) -> List[int]
```

Teilerfremde Zahlen groesser als eins, aus denen jede der gegebenen –
quadratfrei – ein Produkt ist: aus 6 und 10 werden 2, 3 und 5. Ein
gemeinsamer Teiler g von b und n teilt b in g und b/g, n in g und n/g;
was von n bleibt, hat mit keinem einen gemeinsam.

### _quadratfrei

```python
@lru_cache(maxsize=None)
def _quadratfrei(n: int) -> Tuple[int, int]
```

`n = s²·m` mit `m` quadratfrei, fuer `n ≥ 1`: `(s, m)`. Geteilt
wird durch jede Zahl p mit p³ hoechstens dem Rest – was danach bleibt,
hat hoechstens zwei Primfaktoren und ist ein Quadrat oder quadratfrei.


## Konstanten

- `Glied = Tuple[int, Fraction]` – Ein Glied einer [[opencivil.algebra.zahl#Zahl|Zahl]]: die quadratfreie Zahl unter der Wurzel und der Bruch davor.
- `Koeffizient = Union[int, Fraction, Zahl]` – Ein Koeffizient eines Polynoms: eine ganze Zahl, ein Bruch oder eine [[opencivil.algebra.zahl#Zahl|Zahl]] mit Wurzel.

## Braucht

- [[opencivil.core.sprache]]

## Gebraucht von

- [[opencivil.algebra]]
- [[opencivil.algebra.gauss]]
- [[opencivil.algebra.nullstellen]]
- [[opencivil.algebra.polynom]]
- [[opencivil.algebra.quotient]]
