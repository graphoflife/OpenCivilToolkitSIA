---
erzeugt: 09bbc7dc1b99
art: modul
tags: [modul]
---
> [!abstract] opencivil/algebra/gauss.py
> lineare Gleichungen mit Polynomen, genau.
> Paket [[opencivil.algebra]] · [Quelltext](../../opencivil/algebra/gauss.py)

## VERANTWORTUNG

Loest `K · x = f` genau, fuer mehrere rechte Seiten auf einmal – im
Balkensystem analytisch je Lastfall und Zeichen eine. Die Eintraege sind
Polynome, Brueche oder Zahlen mit Wurzel.


## UEBER EINEM NENNER

Die Loesung ([[opencivil.algebra.gauss#Loesung|Loesung]]) ist ungekuerzt: je Unbekannte ein Polynom
ueber der Determinante. So rechnet weiter, wer aus ihr etwas bildet, und
kuerzt erst am Ende – auch nach einem Grenzwert Ω → ∞, fuer den nur die
Leitkoeffizienten in Ω zaehlen ([[opencivil.algebra.quotient#grenzwert|grenzwert]]).
Gekuerzt vor dem Grenzwert kostete es einen ggT in Ω und allen anderen
Veraenderlichen; danach bleiben die anderen.


## OHNE BRUECHE (BAREISS)

Gerechnet wird nicht mit Bruechen, deren Kuerzen je Schritt einen ggT
kostet, sondern mit Polynomen allein. Nach dem Schritt k steht in Zeile i,
Spalte j der Minor aus den Zeilen 0…k und i, den Spalten 0…k und j:

```
a_ij ← (p_k · a_ij − a_ik · a_kj) / p_(k−1)
```

mit dem Pivot p_k und dem davor; die Teilung geht immer auf (Sylvester).
Die Zeilen werden vorher mit dem Hauptnenner ihrer Koeffizienten
malgenommen: dann bleiben alle Zahlen ganz. Am Ende ist p_(n−1) die
Determinante D, `D·x` hat Polynome (Cramer), und erst jede Loesung wird
einmal gekuerzt.


## DUENN BESETZT, NACHGEZOGEN

Eine Steifigkeitsmatrix ist duenn: ein Stab koppelt nur die Unbekannten
seiner Enden. Jede Zeile ist ein dict ihrer Spalten, die nicht null sind.
Eine Zeile, die im Schritt k in der Spalte k nichts hat, aendert sich nur
um den Faktor p_k/p_(k−1); das wird nicht gerechnet, sondern nachgeholt,
wenn sie wieder gebraucht wird: vom Stand t auf k−1 mal p_(k−1) durch p_t.
So kostet eine Elimination, was die Bandbreite verlangt, nicht n³.


## DAS PIVOT

Die Diagonale, sonst die erste Zeile darunter, die in der Spalte nicht
null ist – genau null, nicht bis auf Rundung. Steht keine da, bestimmen
die Gleichungen diese Unbekannte nicht ([[opencivil.algebra.gauss#Singulaer|Singulaer]]): das System ist
beweglich.


## DIE GRENZE

Allgemein gerechnet wachsen die Eintraege mit jeder Elimination. Hat einer
mehr Glieder als `grenze`, bricht die Rechnung ab ([[opencivil.algebra.gauss#ZuGross|ZuGross]]),
statt die Seite minutenlang anzuhalten.

## Inhalt

### Singulaer

```python
class Singulaer(ArithmeticError)
```

Die Gleichungen bestimmen eine Unbekannte nicht: `unbekannte` ist ihre Nummer.

### ZuGross

```python
class ZuGross(ArithmeticError)
```

Ein Eintrag hat mehr Glieder, als die Grenze erlaubt.

### Loesung

```python
@dataclass
class Loesung
```

`x = zaehler/nenner` (UEBER EINEM NENNER): `zaehler[s][i]` fuer die
rechte Seite `s` und die Unbekannte `i`, `nenner` die Determinante
– bis auf einen Faktor.

- `nenner: Polynom`
- `zaehler: List[List[Polynom]]`

#### Loesung.quotient

```python
def quotient(self, s: int, i: int) -> Quotient
```

Die Unbekannte `i` der rechten Seite `s`, gekuerzt.

#### Loesung.quotienten

```python
def quotienten(self) -> List[List[Quotient]]
```

Alle, gekuerzt – je rechte Seite eine Liste.

### loese

```python
def loese(matrix: Sequence[Zeile], rechte_seiten: Sequence[Zeile], grenze: Optional[int]=None) -> Loesung
```

`x` mit `K · x = f` fuer jede rechte Seite `f`, ueber einem Nenner.
`K` ist quadratisch, je Zeile dicht oder duenn; ebenso jede rechte
Seite.

### _ohne_nenner

```python
def _ohne_nenner(zeile: Dict[int, Quotient]) -> Dict[int, Polynom]
```

Die Zeile mal dem Hauptnenner ihrer Eintraege – Polynome mit ganzen
Koeffizienten, wo keine Wurzel darin steht. Die Loesung aendert das nicht.


## Konstanten

- `Zeile = Union[Sequence[object], Mapping[int, object]]` – Eine Zeile oder rechte Seite: dicht als Folge oder duenn als Spalte → Wert.

## Braucht

- [[opencivil.algebra.polynom]]
- [[opencivil.algebra.quotient]]
- [[opencivil.algebra.zahl]]
- [[opencivil.core.sprache]]

## Gebraucht von

- [[opencivil.algebra]]
