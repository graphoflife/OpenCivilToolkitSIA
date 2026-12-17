---
erzeugt: bcdadf8403ea
art: modul
tags: [modul]
---
> [!abstract] opencivil/analytisch/verlauf.py
> Polynome mit Formeln als Koeffizienten: Lasten und Verlaeufe eines Stabs.
> Paket [[opencivil.analytisch]] · [Quelltext](../../opencivil/analytisch/verlauf.py)

## VERANTWORTUNG

Was laengs eines Stabs geschieht, genau: die arbeitsgleichen Knotenkraefte
seiner Lasten und die Verlaeufe von N, V, M, der Verschiebungen u und w,
der Verdrehung φ und der Verschiebungen u_x und u_z im System. Jeder
Verlauf ist ein Polynom in x ([[opencivil.analytisch.verlauf#GenauesPolynom|GenauesPolynom]]), dessen
Koeffizienten Formeln sind – Brueche in den Zeichen
([[opencivil.algebra.quotient#Quotient|Quotient]]). `x` zaehlt in Vielfachen von L
ab dem Anfang des Stabs.


## DIESELBEN REGELN WIE MIT ZAHLEN

Die Formfunktionen kommen aus [[opencivil.stabwerk.stab]], die Regeln
der Verlaeufe – `dN/dx = -p_x`, `dV/dx = p_y`, `dM/dx = V - m`,
`u' = N/EA`, `v'' = M/EI` – aus
[[opencivil.stabwerk.verlauf#ebener_verlauf|opencivil.stabwerk.verlauf.ebener_verlauf]]: beide rechnen hier mit
[[opencivil.analytisch.verlauf#GenauesPolynom|GenauesPolynom]] statt mit Kommazahlen. Nur integriert wird anders:
das Balkensystem nach Gauss an drei Punkten, hier genau – fuer eine
lineare Last ist beides dasselbe, und ein Test haelt es fest.


## VORZEICHEN

Wie im Balkensystem ([[opencivil.stabwerk.verlauf]]): `N > 0` ist
Zug, `M > 0` zieht an der gestrichelten Faser, `w` zeigt zu ihr hin,
`u` laengs vom Anfang zum Ende, `φ` im Gegenuhrzeigersinn.

## Inhalt

### GenauesPolynom

```python
class GenauesPolynom
```

`k[0] + k[1]·x + k[2]·x² + …` – je Koeffizient ein
[[opencivil.algebra.quotient#Quotient|Quotient]]. Dieselbe Schnittstelle wie
[[opencivil.stabwerk.verlauf#Polynom|opencivil.stabwerk.verlauf.Polynom]].

#### GenauesPolynom.durch

```python
@classmethod
def durch(cls, x0: Any, y0: Any, x1: Any, y1: Any) -> 'GenauesPolynom'
```

Die Gerade durch zwei Punkte – waagrecht, wo sie zusammenfallen.

#### GenauesPolynom.toleranz

```python
@staticmethod
def toleranz(L: Any) -> int
```

Genau: zwei Stellen sind nur dann eine, wenn sie gleich sind.

#### GenauesPolynom.grad

```python
@property
def grad(self) -> int
```

#### GenauesPolynom.stammfunktion

```python
def stammfunktion(self, ab: Any) -> 'GenauesPolynom'
```

`∫_ab^x p(ξ) dξ` – null bei `x = ab`.

#### GenauesPolynom.integral

```python
def integral(self, a: Any, b: Any) -> Quotient
```

`∫_a^b p(x) dx`.

#### GenauesPolynom.ableitung

```python
def ableitung(self) -> 'GenauesPolynom'
```

#### GenauesPolynom.verschoben

```python
def verschoben(self, um: Any) -> 'GenauesPolynom'
```

`q(x) = p(x - um)` – nach Horner, wie [[opencivil.stabwerk.verlauf#Polynom.verschoben|opencivil.stabwerk.verlauf.Polynom.verschoben]].

### knotenlasten

```python
def knotenlasten(L: Any, lasten: Sequence[st.Teillast]) -> List[Quotient]
```

Die arbeitsgleichen Knotenkraefte (6) in den Achsen eines Stabs der
Laenge `L` – `f_i = ∫ N_i·p + N_i'·m dx`, genau integriert, und die
Einzellasten an ihren Stellen ([[opencivil.stabwerk.stab#knotenlasten|opencivil.stabwerk.stab.knotenlasten]]).

### Intervall

```python
@dataclass
class Intervall
```

Ein Stueck eines Stabs ohne Laststelle: alles darauf Polynome in x ab
dem Stabanfang, in Vielfachen von L. `u` laengs, `w` quer zur
gestrichelten Faser, `phi` im Gegenuhrzeigersinn; `ux` und `uz` in
den Achsen des Systems.

- `x0: Any`
- `x1: Any`
- `N: GenauesPolynom`
- `V: GenauesPolynom`
- `M: GenauesPolynom`
- `u: GenauesPolynom`
- `w: GenauesPolynom`
- `phi: GenauesPolynom`
- `ux: GenauesPolynom`
- `uz: GenauesPolynom`

### bei

```python
def bei(intervalle: Sequence[Intervall], x: Any, links: bool=False) -> Intervall
```

Das Intervall an der Stelle `x` – an einer Sprungstelle das rechte, mit `links` das linke.

### faser

```python
def faser(c: Any, s: Any) -> Tuple[Any, Any]
```

Wohin `w` zeigt, an einem Stab mit der Richtung `(c, s)` im System:
zur gestrichelten Faser, rechts vom Stab, `(s, −c)` – an einem Stab,
der nach rechts laeuft, nach unten. Die Zeichnung legt die Faser dorthin
([[opencivil.web.analytischdaten|opencivil.web.analytischdaten.stabachsen]]).

### intervall

```python
def intervall(i: EbenesIntervall, c: Any, s: Any) -> Intervall
```

Ein Intervall der Regeln mit Zahlen (`v` nach links, y des Stabs) als
eines dieser App – fuer einen Stab mit der Richtung `(c, s)` im System.


## Konstanten

- `X = GenauesPolynom((0, 1))` – `x` selbst.

## Braucht

- [[opencivil.algebra]]
- [[opencivil.core.sprache]]
- [[opencivil.stabwerk.stab]]
- [[opencivil.stabwerk.verlauf]]

## Gebraucht von

- [[opencivil.analytisch.darstellung]]
- [[opencivil.analytisch.extremwerte]]
- [[opencivil.analytisch.rechnung]]
- [[opencivil.web.analytischdaten]]
