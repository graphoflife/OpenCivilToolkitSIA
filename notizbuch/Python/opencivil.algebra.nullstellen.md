---
erzeugt: fce1c85bf8d1
art: modul
tags: [modul]
---
> [!abstract] opencivil/algebra/nullstellen.py
> wo ein Polynom in einer Veraenderlichen null wird.
> Paket [[opencivil.algebra]] · [Quelltext](../../opencivil/algebra/nullstellen.py)

## VERANTWORTUNG

Ein Moment ist dort am groessten, wo die Querkraft null wird – im
Balkensystem analytisch genau: x = L/2, x = L/√3. [[opencivil.algebra.nullstellen#nullstellen|nullstellen]] gibt
die Nullstellen eines Polynoms in einer Veraenderlichen in einem offenen
Intervall, je als [[opencivil.algebra.nullstellen#Nullstelle|Nullstelle]]: genau, wo es geht, sonst zwischen
zwei Bruechen eingeschlossen und als Kommazahl.

WIE:
1. Mehrfache Nullstellen fallen weg: p durch ggT(p, p').
2. Die Sturmsche Kette zaehlt die Nullstellen in einem Intervall (u, o]:
   so viele, wie die Zeichenwechsel der Kette bei u die bei o
   uebersteigen. Halbiert, bis jede ihr eigenes Intervall hat – ueber die
   ganze Zahlengerade, bis zur Schranke von Cauchy –, und darin weiter
   halbiert.
3. Ist eine Nullstelle rational, so ist sie der einfachste Bruch eines
   Intervalls, das eng genug ist: bei ganzen Koeffizienten teilt ihr
   Nenner den Leitkoeffizienten a, und zwei Brueche mit solchen Nennern
   liegen mindestens 1/a² auseinander. Mit Wurzeln in den Koeffizienten
   gibt es diese Schranke nicht; dort wird der einfachste Bruch eines
   sehr engen Intervalls bloss versucht. Jede rationale wird genau
   eingesetzt und abgeteilt.
4. Bleibt ein Teil vom ersten Grad, ist seine Nullstelle genau; bleibt
   einer vom zweiten, gibt die Formel seine beiden als Zahl mit Wurzel,
   (1 + √33)/16 – wo die Wurzel der Diskriminante eine kurze ist
   ([[opencivil.algebra.zahl#wurzel_kurz|wurzel_kurz]]): aus einem Bruch, wo ihr
   Radikand klein bleibt, aus a + b·√c, wo sie sich so entschachteln
   laesst. Mit EA = 1000·EI/L² haette die Diskriminante leicht zwanzig
   Stellen: sie zu zerlegen dauerte Minuten, und lesen koennte man die
   Wurzel nicht.
5. Was dann bleibt, ist eine Kommazahl mit Intervall, «≈ 0.4226».

## Inhalt

### Nullstelle

```python
@dataclass(frozen=True)
class Nullstelle
```

Eine Nullstelle: `genau`, wo es geht, sonst zwischen `unten` und `oben`.

- `naeherung: float`
- `genau: Optional[Koeffizient] = None`
- `unten: Optional[Fraction] = None`
- `oben: Optional[Fraction] = None`

#### Nullstelle.ist_genau

```python
@property
def ist_genau(self) -> bool
```

### nullstellen

```python
def nullstellen(p: Polynom, name: str, von, bis) -> List[Nullstelle]
```

Die Nullstellen von `p` in `(von, bis)`, der Groesse nach – jede
einmal, auch wo sie mehrfach ist. `p` ist ein Polynom in `name`
allein, `von` und `bis` sind Brueche.

### _sturm

```python
def _sturm(k: Sequence[Koeffizient]) -> List[List[Koeffizient]]
```

Die Sturmsche Kette: p, p', dann je der negative Rest der beiden davor.

### _wechsel

```python
def _wechsel(kette: Sequence[Sequence[Koeffizient]], x: Fraction) -> int
```

Wie oft das Vorzeichen der Kette bei `x` wechselt – Nullen zaehlen nicht.

### _isoliert

```python
def _isoliert(kette, grenzen: Sequence[Fraction]) -> List[Tuple[Fraction, Fraction]]
```

Intervalle `(u, o]`, in jedem genau eine Nullstelle – zwischen je zwei
benachbarten `grenzen`; keines reicht ueber eine Grenze.

### _eingeengt

```python
def _eingeengt(kette, u: Fraction, o: Fraction, breite: Fraction) -> Tuple[Fraction, Fraction]
```

Das Intervall `(u, o]` einer Nullstelle, halbiert, bis es hoechstens `breite` hat.

### _rational_genug

```python
def _rational_genug(k: Sequence[Koeffizient]) -> Fraction
```

Wie eng ein Intervall sein muss, damit sein einfachster Bruch die
Nullstelle ist, wo sie rational ist (WIE, 3.) – mit Wurzeln in den
Koeffizienten eine feste, sehr enge Breite.

### _einfachster

```python
def _einfachster(u: Fraction, o: Fraction) -> Fraction
```

Der Bruch mit dem kleinsten Nenner in `[u, o]` – ueber den Kettenbruch.

### _durch_linear

```python
def _durch_linear(k: Sequence[Koeffizient], r: Fraction) -> List[Koeffizient]
```

`k(x)/(x − r)` fuer eine Nullstelle `r` – nach Horner.

### _quadratisch

```python
def _quadratisch(k: Sequence[Koeffizient]) -> Optional[List[Koeffizient]]
```

Die beiden Nullstellen von `k[0] + k[1]·x + k[2]·x²` genau – None, wo
die Wurzel der Diskriminante keine kurze ist ([[opencivil.algebra.nullstellen#_wurzel_genau|_wurzel_genau]]).
Nur fuer reelle: die Nullstellen sind schon gezaehlt.

### _wurzel_genau

```python
def _wurzel_genau(d: Koeffizient) -> Optional[Koeffizient]
```

`√d` fuer `d > 0` als Bruch oder Zahl, wo sie kurz ist
([[opencivil.algebra.zahl#wurzel_kurz|wurzel_kurz]]) – aus einem Bruch, und aus
`a + b·√c`, wo sie sich entschachteln laesst: mit `e = √(a² − b²c)`
rational ist sie `√((a + e)/2) ± √((a − e)/2)`. Sonst None.

### _betrag_oben

```python
def _betrag_oben(x: Koeffizient) -> Fraction
```

Ein Bruch, der mindestens so gross ist wie `|x|` – mit √m hoechstens isqrt(m) + 1.


## Konstanten

- `GENAUIGKEIT = Fraction(1, 2 ** 52)` – So eng wird eine Nullstelle eingeschlossen, die nur genaehert ist – gemessen am Intervall.

## Braucht

- [[opencivil.algebra.polynom]]
- [[opencivil.algebra.zahl]]
- [[opencivil.core.sprache]]

## Gebraucht von

- [[opencivil.algebra]]
- [[opencivil.analytisch.extremwerte]]
