---
erzeugt: 8f2e971a404f
art: modul
tags: [modul]
---
> [!abstract] opencivil/analytisch/herleitung.py
> wie das Balkensystem analytisch seine Rechnung aufschreibt.
> Paket [[opencivil.analytisch]] · [Quelltext](../../opencivil/analytisch/herleitung.py)

## VERANTWORTUNG

Dieselbe Herleitung wie im Balkensystem ([[opencivil.stabwerk.herleitung]]),
nur in Formeln: die Annahmen und die Vereinfachung, das System in
Tabellen, die Ansaetze, die Steifigkeitsmatrix ohne Einheiten, solange sie
klein genug ist, und je Lastfall und Kombination die Verschiebungen der
Knoten, die Kraefte an den Stabenden, die Lagerkraefte, die Verlaeufe, die
Extremwerte und die Gleichgewichtsprobe – diese genau null.


## WAS VOM BALKENSYSTEM KOMMT

Was dort steht und hier gilt, steht nur dort: die Saetze ueber Gelenke und
gestrichene Drehungen, die Regeln der Verlaeufe, das Gleichungssystem und
das Lager, das sich verschiebt ([[opencivil.stabwerk.art#Konstanten|EBENE]],
[[opencivil.stabwerk.herleitung]]). Neu sind die Steifigkeitsmatrix und
die Lasten mit der Laenge ℓ eines Stabs – hier ist L die Bezugslaenge.

## Inhalt

### schreiben

```python
def schreiben(p: Protokoll, system: System, e: Ergebnis, extreme: Optional[Callable[[str], Dict[str, Dict[str, Extreme]]]]=None) -> None
```

Die ganze Herleitung eines gerechneten Systems. `extreme` gibt je Fall,
nach seinem Namen, die Extremwerte – wer sie schon hat, rechnet sie
nicht zweimal ([[opencivil.analytisch.werk#AnalytischerBefund|AnalytischerBefund]]).

### _zeichen_der_last

```python
def _zeichen_der_last(last) -> List[str]
```

In welchen Zeichen eine Last steht – eine Verschiebung in keinem.

### _steifigkeit

```python
def _steifigkeit(faktor, zeichen: str) -> str
```

`2EI`, `EA` – `∞`, wo der Faktor None ist.

### _halt

```python
def _halt(halt: Halt, feder: str)
```

Wie ein Lager haelt: fest, frei, oder eine Feder als Vielfaches von k oder k_φ.

### _Fall

```python
class _Fall
```

Was ein Fall aufschreibt – und ob eine Formel zu lang war, um dazustehen.

#### _Fall.kurz

```python
def kurz(self, latex: str) -> str
```

Die Formel – oder ⋯, wo sie laenger ist als [[opencivil.analytisch.herleitung#Konstanten|LAENGSTE_FORMEL]].

#### _Fall.formel

```python
def formel(self, wert, art: str) -> Mathe
```

#### _Fall.schreiben

```python
def schreiben(self) -> None
```

#### _Fall.vorgegeben

```python
def vorgegeben(self) -> None
```

#### _Fall.verschiebungen

```python
def verschiebungen(self) -> None
```

#### _Fall.stabenden

```python
def stabenden(self) -> None
```

#### _Fall.lagerkraefte

```python
def lagerkraefte(self) -> None
```

#### _Fall.verlaeufe

```python
def verlaeufe(self) -> None
```

#### _Fall.extremwerte

```python
def extremwerte(self) -> None
```

#### _Fall.wert

```python
def wert(self, w: Extremwert, art: str) -> Mathe
```

#### _Fall.gleichgewicht

```python
def gleichgewicht(self) -> None
```

### _kommazahl

```python
def _kommazahl(x: float) -> str
```

Vier gueltige Ziffern – fuer eine Stelle oder einen Wert, der nur genaehert ist.


## Konstanten

- `UNBEKANNTE_MIT_MATRIX = 8` – Bis zu so vielen Unbekannten steht die Steifigkeitsmatrix da – weniger als im Balkensystem: in Zeichen ist jeder Eintrag breiter als eine Zahl.
- `LAENGSTE_FORMEL = 2000` – So viele Zeichen LaTeX darf eine Formel haben, die dasteht – eine laengere liest niemand, und die Seite setzte sie lange.
- `STEIFIGKEIT_LATEX = '\\mathbf{k} = \\begin{bmatrix} \\frac{EA_i}{\\ell} & 0 & 0 & -\\frac…` – Die Steifigkeitsmatrix eines Stabs der Laenge ℓ; EI_i und EA_i sind seine Vielfachen von EI und EA.
- `LASTEN_LATEX = "f_i = \\int_0^{\\ell} N_i(x) \\cdot p(x)\\,\\mathrm{d}x + \\sum_j N_…` – Die arbeitsgleichen Knotenkraefte, genau integriert.
- `VERHAELTNISSE_LATEX = 'L = 1 \\qquad EI = 1 \\qquad \\overline{EA} = \\frac{EA\\,L^{2}}{EI}…` – Ohne Einheiten: woraus die Verhaeltnisse werden.
- `_ART = {feld: art for feld, art, _ in GROESSEN}` – Je Groesse eines Verlaufs ihre Art und ihr Zeichen in einer Formel.
- `_ZEICHEN = {feld: zeichen for feld, _, zeichen in GROESSEN}`

## Braucht

- [[opencivil.algebra]]
- [[opencivil.analytisch.darstellung]]
- [[opencivil.analytisch.extremwerte]]
- [[opencivil.analytisch.modell]]
- [[opencivil.analytisch.rechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.stabwerk.art]]
- [[opencivil.stabwerk.herleitung]]
- [[opencivil.stabwerk.modell]]

## Gebraucht von

- [[opencivil.analytisch.werk]]
