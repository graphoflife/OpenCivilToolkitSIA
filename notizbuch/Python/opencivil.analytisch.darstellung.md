---
erzeugt: 5e5e630e2618
art: modul
tags: [modul]
---
> [!abstract] opencivil/analytisch/darstellung.py
> die Ergebnisse als Formeln: LaTeX und Klartext.
> Paket [[opencivil.analytisch]] · [Quelltext](../../opencivil/analytisch/darstellung.py)

## VERANTWORTUNG

Die Rechnung ([[opencivil.analytisch.rechnung|rechnung]]) kennt keine
Einheiten: L = 1 und EI = 1, und was allgemein bleibt, steht in den
Verhaeltnissen α, κ und κ_φ. Hier bekommt ein Ergebnis seine Einheiten
zurueck und wird geschrieben – in LaTeX fuer Herleitung und Bericht, als
Klartext fuer die Zeichnung: `qL²/8`, `5qL⁴/(384EI)`,
`FkL³/(kL³ + 3EI)`.


## ZURUECK MIT EINHEITEN

Ein Glied des Zaehlers mit dem Zeichen q, F oder M – oder keinem, dann
ist es Zwang – steht fuer die Einheit des Zeichens mal der Einheit der
Art ([[opencivil.analytisch.rechnung#Konstanten|EINHEIT_DER_ZEICHEN]],
[[opencivil.analytisch.rechnung#Konstanten|EINHEIT_DER_ART]]). Die
Verhaeltnisse werden, was sie sind: α^a·κ^b·κ_φ^c ist
EA^a·k^b·k_φ^c·L^(2a+3b+c) durch EI^(a+b+c). Zaehler und Nenner sind
danach Summen von Gliedern in q, F, M, EA, k, k_φ, EI und L, auch mit
negativen Exponenten. Mit «alles in EA» ist EI = EA·L²/a, a das
Verhaeltnis der Vereinfachung.


## GEKUERZT GESCHRIEBEN

Was alle Glieder des Zaehlers gemeinsam haben – Potenzen und eine Zahl
–, steht vor dem Bruch, ebenso beim Nenner; was bleibt, steht in
Klammern. Ist der Nenner eine Zahl, steht jedes Zeichen fuer sich:
`qL²/8 + FL/4` statt `L(qL + 2F)/8`.


## OHNE EINHEITEN GESCHRIEBEN

Was so bleibt, wie es gerechnet wird – die Steifigkeitsmatrix der
Herleitung –, steht in den Verhaeltnissen. Geschrieben heissen sie
EA̅ = EA·L²/EI, k̄ = k·L³/EI und k̄_φ = k_φ·L/EI: α ist in der Herleitung
der Winkel eines Stabs.


## EIN VERLAUF

ist ein Polynom in x, ab dem Anfang des Stabs
([[opencivil.analytisch.verlauf|verlauf]]). Ohne Einheiten zaehlt x in L:
das Glied `c·x^j` ist mit Einheiten `c·x^j/L^j` mal der Einheit der
Art.

## Inhalt

### Schrift

```python
@dataclass(frozen=True)
class Schrift
```

Wie Zahlen, Faktoren, Brueche und Klammern aussehen: LaTeX oder Klartext.

- `namen: Mapping[str, str]`
- `potenz: Callable[[str, int], str]`
- `wurzel: Callable[[int], str]`
- `bruch: Callable[[str, str], str]`
- `abstand: str` – Zwischen zwei Faktoren, wo einer mehr als ein Buchstabe ist: EA L², q EA.
- `ungefaehr: Callable[[str, str], str]` – Eine genaeherte Zahl mal einer Formel: `≈ 0.06415·qL²`.
- `in_einer_zeile: bool` – Ob ein Bruch in einer Zeile steht, `a/b`: dann braucht ein Zaehler, der eine Summe ist, Klammern, und ein Nenner aus mehr als einem Teil auch.

#### Schrift.klammer

```python
def klammer(self, text: str) -> str
```

### _teil

```python
def _teil(name: str, e: int, schrift: Schrift) -> Tuple[str, str]
```

Ein Faktor mit seinem Exponenten, als Teil eines Produkts.

### zahl

```python
def zahl(c: Koeffizient, schrift: Schrift=LATEX) -> str
```

Eine genaue Zahl für sich: `1/3`, `√2/2`, `-3`.

### _zahl_teile

```python
def _zahl_teile(c: Koeffizient, schrift: Schrift) -> Tuple[str, int]
```

Zaehler als Text und Nenner einer Zahl `c ≥ 0`: `(√2, 2)` fuer √2/2.

### _wurzelsumme

```python
def _wurzelsumme(teile: Sequence[Tuple[int, int]], schrift: Schrift) -> str
```

`Σ n·√m` mit ganzen `n`: `1 + 2√3`.

### _mit_einheiten

```python
def _mit_einheiten(wert: Quotient, art: str, potenz_x: int, v: Vereinfachung) -> Tuple[List[_Glied], List[_Glied]]
```

Zaehler und Nenner eines Ergebnisses als Glieder mit Einheiten (ZURUECK MIT EINHEITEN).

### _verhaeltnisse

```python
def _verhaeltnisse(exponenten: Mapping[str, int]) -> Tuple[List[int], str]
```

Die Potenzen der Verhaeltnisse eines Glieds mit Einheiten – und sein Zeichen.

### _in_ea

```python
def _in_ea(glieder: Sequence[_Glied], ea: Fraction) -> List[_Glied]
```

EI = EA·L²/ea (IN DER BEZUGSSTEIFIGKEIT EA).

### _Bruch

```python
@dataclass(frozen=True)
class _Bruch
```

`± p/q · oben/unten · zaehler/nenner` – die beiden Summen ohne Gemeinsames.

- `negativ: bool`
- `zahl: Fraction`
- `oben: Potenzen`
- `unten: Potenzen`
- `zaehler: Tuple[_Glied, ...]`
- `nenner: Tuple[_Glied, ...]`

### _bruch

```python
def _bruch(zaehler: Sequence[_Glied], nenner: Sequence[_Glied]) -> _Bruch
```

**GEKUERZT GESCHRIEBEN**

### _herausheben

```python
def _herausheben(glieder: Sequence[_Glied]) -> Tuple[Potenzen, Fraction, List[_Glied]]
```

Was alle Glieder gemeinsam haben – die kleinsten Potenzen und eine Zahl – und was bleibt.

### _inhalt

```python
def _inhalt(zahlen: Sequence[Koeffizient]) -> Fraction
```

Der groesste Bruch, der alle Zahlen ganz laesst – mit dem Vorzeichen der
ersten, so dass sie nach dem Teilen positiv ist.

### _ohne_eins

```python
def _ohne_eins(glieder: Sequence[_Glied]) -> Tuple[_Glied, ...]
```

Eine Summe, die bloss 1 ist, faellt weg.

### _produkt

```python
def _produkt(zahl_: int, potenzen: Potenzen, summe: Sequence[_Glied], schrift: Schrift) -> Tuple[str, int, int]
```

Zahl, Faktoren und eine Summe hintereinander – leer, wo alles 1 ist.
Dazu, wie viele Teile vor der Summe stehen und ob eine Summe folgt.

### _glied_teile

```python
def _glied_teile(c: Koeffizient, potenzen: Potenzen, schrift: Schrift) -> List[Tuple[str, str]]
```

Die Teile eines Glieds `c ≥ 0` mit Faktoren: Zahl (ohne 1), Wurzel, Faktoren.

### _verbinden

```python
def _verbinden(teile: Sequence[Tuple[str, str]], schrift: Schrift) -> str
```

Teile eines Produkts nebeneinander, je Teil seine Art
([[opencivil.analytisch.darstellung|ZAHL]], `KURZ`, `LANG`).

### formel

```python
def formel(wert: Quotient, art: str, v: Vereinfachung, schrift: Schrift=LATEX, potenz_x: int=0) -> str
```

Ein Ergebnis der Art `art` – `kraft`, `moment`, `verschiebung`
oder `verdrehung` – mit seinen Einheiten geschrieben, mal `x^potenz_x`
(EIN VERLAUF). Ist der Nenner eine Zahl, steht jedes Zeichen fuer sich.

### _verketten

```python
def _verketten(teile: Sequence[str]) -> str
```

Summanden mit ihren Vorzeichen: `a - b + c`.

### verlauf

```python
def verlauf(p: GenauesPolynom, art: str, v: Vereinfachung, schrift: Schrift=LATEX) -> str
```

Ein Verlauf in x, je Potenz ein Summand, die hoechste zuletzt: `qLx/2 - qx²/2`.

### vielfaches

```python
def vielfaches(c: Koeffizient, zeichen: str, schrift: Schrift=LATEX) -> str
```

`c` mal einem Faktor aus [[opencivil.analytisch.darstellung#Konstanten|FAKTOREN]]: `2EI`, `EA`, `L/2`, `√2·L` – `0` fuer null.

### laenge

```python
def laenge(x: Koeffizient, schrift: Schrift=LATEX) -> str
```

Eine Laenge in Vielfachen von L: `L/2`, `√2·L`, `0`.

### kommazahl

```python
def kommazahl(x: float) -> str
```

Vier gueltige Ziffern – fuer eine Stelle oder einen Wert, der nur genaehert ist.

### extremwert

```python
def extremwert(w: Extremwert, art: str, v: Vereinfachung, schrift: Schrift=LATEX) -> str
```

Der Wert eines Extremwerts – wo seine Stelle nur genaehert ist, `≈ 0.06415·qL²`.

### gleichung

```python
def gleichung(zeichen: str, w: Extremwert, art: str, v: Vereinfachung, schrift: Schrift=LATEX) -> str
```

Ein Extremwert mit seinem Zeichen: `M = qL²/8` – genaehert `M ≈ 0.06415·qL²`.

### stelle

```python
def stelle(s: Stelle, schrift: Schrift=LATEX) -> str
```

Wo ein Extremwert liegt, ab dem Anfang des Stabs: `L/2`, `L/√3` – genaehert `≈ 0.4226·L`.

### polynom

```python
def polynom(p: Polynom | Quotient, schrift: Schrift=LATEX) -> str
```

Ein Ausdruck ohne Einheiten, so wie er gerechnet wird – in α, κ, κ_φ
und Ω: fuer die Steifigkeitsmatrix der Herleitung.

### _zusammengesetzt

```python
def _zusammengesetzt(p: Polynom) -> bool
```

Ob ein Nenner in einer Zeile Klammern braucht: mehr als ein Glied, oder eines mit Zahl oder zwei Faktoren.

### bezuege

```python
def bezuege(v: Vereinfachung, schrift: Schrift=LATEX, *, steifigkeit: bool=True, federn: Tuple[bool, bool]=(True, True), lasten: Sequence[str]=('q', 'F', 'M'), fuer_die_zeichnung: bool=False) -> List[str]
```

Wie die Groessen zueinander stehen, als Gleichungen: `EA = 1000·EI/L²`,
`F = qL`. Nur, was die Vereinfachung festlegt – oder mit
`fuer_die_zeichnung` alles, womit gezeichnet wird; die Lasten dann
erst, wo mehr als ein Zeichen vorkommt ([[opencivil.analytisch.darstellung#_lastbezug|_lastbezug]]).
`steifigkeit`, `federn` (Weg, Drehung) und `lasten` sagen, was im
System vorkommt.

### _lastbezug

```python
def _lastbezug(v: Vereinfachung, lasten: Sequence[str]) -> Optional[str]
```

Worin die Lasten stehen: im gewaehlten Zeichen – sonst, fuer die
Zeichnung, im ersten von q, F und M, das vorkommt, und in keinem, wo nur
eines vorkommt: eine Last allein zeichnet sich in jedem Massstab gleich,
und ein Balken nur mit F zeichnet sich nicht «mit F = qL».

### bezuege_im_system

```python
def bezuege_im_system(system: System, schrift: Schrift=LATEX, *, fuer_die_zeichnung: bool=False, veraenderliche: Optional[AbstractSet[str]]=None) -> List[str]
```

[[opencivil.analytisch.darstellung#bezuege|bezuege]] fuer ein System: mit den Federn und den Zeichen der
Lasten, die darin vorkommen – ein Lager, das sich bewegt, in keinem.
Mit `veraenderliche`, denen, die in Ergebnissen stehen, nur was darin
vorkommt: ein Verhaeltnis der Steifigkeiten, das dort steht, eine Last,
deren Zeichen dort steht – im einfachen Balken etwa kein EA.

### verhaeltnisse

```python
def verhaeltnisse(system: System) -> List[str]
```

Welche Verhaeltnisse der Vereinfachung in den Formeln eines Systems
vorkommen, nach ihrem Feld: `ea` immer, `k` und `k_phi` mit einer
Feder in der Richtung, `f` und `m`, wo eine Last in F oder M in
einem anderen Zeichen steht oder eine andere in ihm ([[opencivil.analytisch.darstellung#_lastbezug|_lastbezug]])
– gleich, ob sie festliegen oder nur fuer die Zeichnung gelten (wie
[[opencivil.analytisch.darstellung#bezuege|bezuege]]).

### _im_system

```python
def _im_system(system: System) -> Tuple[Tuple[bool, bool], List[str]]
```

Ob Federn fuer Weg und Drehung vorkommen – und in welchen Zeichen die Lasten stehen.

### _zeichen_der_last

```python
def _zeichen_der_last(last: Any) -> List[str]
```

In welchen Zeichen eine Last steht – eine Verschiebung in keinem.


## Konstanten

- `FAKTOREN = ('q', 'F', 'M', 'EA', 'k', 'k_φ', 'EI', 'L', 'x')` – Die Faktoren eines Glieds, in der Folge, in der sie dastehen.
- `_STELLE = {f: i for i, f in enumerate(FAKTOREN)}`
- `_VERHAELTNISSE = {ALPHA: ('EA', 2), KAPPA: ('k', 3), KAPPA_PHI: ('k_φ', 1)}` – Je Verhaeltnis, wofuer es steht: der Faktor und die Potenz von L – durch EI.
- `_HOCH = str.maketrans('0123456789-', '⁰¹²³⁴⁵⁶⁷⁸⁹⁻')`
- `LATEX = Schrift(namen={'q': 'q', 'F': 'F', 'M': 'M', 'EA': 'EA', 'k': 'k', 'k…`
- `KLARTEXT = Schrift(namen={'q': 'q', 'F': 'F', 'M': 'M', 'EA': 'EA', 'k': 'k', 'k…`
- `_LANGE = ('EA', 'EI', 'k_φ', ALPHA, KAPPA_PHI)` – Die Faktoren, die mehr als ein Zeichen sind.
- `_EINS = _Glied(1, (0,) * len(FAKTOREN))`

## Braucht

- [[opencivil.algebra]]
- [[opencivil.analytisch.extremwerte]]
- [[opencivil.analytisch.modell]]
- [[opencivil.analytisch.rechnung]]
- [[opencivil.analytisch.verlauf]]

## Gebraucht von

- [[opencivil.analytisch.herleitung]]
- [[opencivil.web.analytischdaten]]
