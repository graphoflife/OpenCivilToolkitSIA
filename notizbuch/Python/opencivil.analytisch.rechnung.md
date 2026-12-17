---
erzeugt: 95e1658e1925
art: modul
tags: [modul]
---
> [!abstract] opencivil/analytisch/rechnung.py
> das analytische Balkensystem gerechnet: genau und in Zeichen.
> Paket [[opencivil.analytisch]] · [Quelltext](../../opencivil/analytisch/rechnung.py)

## VERANTWORTUNG

Aus einem System ([[opencivil.analytisch.modell|modell]]) die Unbekannten,
die Steifigkeitsmatrix und je Lastfall und Kombination die rechten Seiten
– und nach dem genauen Loesen ([[opencivil.algebra.gauss#loese|opencivil.algebra.loese]]) die
Verschiebungen, die Kraefte der Stabenden, die Lagerkraefte und die
Verlaeufe laengs der Staebe, alles als Formeln.


## WIE IM BALKENSYSTEM

Dieselben Regeln wie [[opencivil.stabwerk.system]], nur eben und genau:

* Liegt ein Knoten auf einem Stab, nicht an dessen Ende, ist er mit ihm
  verbunden; der Stab wird dort geteilt. Staebe, die sich ohne Knoten
  kreuzen, sind nicht verbunden – dazu ein Hinweis.
* Ein Gelenk gibt dem Stabende eine eigene Verdrehung als Unbekannte.
* Haelt nichts die Drehung eines Knotens – kein starr angeschlossener
  Stab, keine Drehfeder, keine Einspannung –, ist sie gestrichen
  ([[opencivil.stabwerk.system#Konstanten|UNBESTIMMT]]), und ein Moment dort ist
  ein Fehler.
* Feste Richtungen sind keine Unbekannten; Federn kommen auf die Diagonale.
* Ein Lager, das sich verschiebt, gibt seine Verschiebung vor: je Teilstab
  `-k·d₀` auf der rechten Seite, an einer Feder `k·u₀`.
* Die Lagerkraft ist, was die Staebe am Knoten abgeben, weniger seine Last.


## OHNE EINHEITEN

Gerechnet wird mit L = 1 und EI = 1. Was dann bleibt, sind reine Zahlen
und die Verhaeltnisse:

```
α = EA·L²/EI      κ = k·L³/EI      κ_φ = k_φ·L/EI
```

– Veraenderliche, solange sie allgemein bleiben, Zahlen, wo die
Vereinfachung sie festlegt ([[opencivil.analytisch.modell#Vereinfachung|Vereinfachung]]).
Ein Stab mit dem EI-Faktor `c` hat die Biegesteifigkeit `c`, mit dem
EA-Faktor `a` die Dehnsteifigkeit `a·α`; eine Feder mit dem Faktor
`c` hat `c·κ` oder `c·κ_φ`.


## DIE ZEICHEN DER LASTEN

Ein Ergebnis ist ein Bruch, in dem die Zeichen q, F und M linear stehen
([[opencivil.algebra.quotient#Quotient|Quotient]]); was ohne sie dasteht, kommt aus
dem Zwang der Lagerverschiebungen. Je Zeichen und Art steht es fuer:

```
Art            q          F          M          Zwang
Kraft          q·L        F          M/L        EI/L²
Moment         q·L²       F·L        M          EI/L
Verschiebung   q·L⁴/EI    F·L³/EI    M·L²/EI    L
Verdrehung     q·L³/EI    F·L²/EI    M·L/EI     1
```

Ein Moment `q/8` ist also `qL²/8`, eine Verschiebung `5q/384` ist
`5qL⁴/(384 EI)`. Geloest wird je Lastfall und Zeichen fuer sich, mit
einer rechten Seite aus reinen Zahlen: so bleibt die Rechnung in den
Verhaeltnissen allein, und die Zeichen kommen erst danach dazu.


## UNENDLICH STEIF – NACH VORGABE, NICHT NACHGESCHLAGEN

Jedes ∞ – EI oder EA eines Stabs – ist dieselbe Veraenderliche Ω, und
jedes Ergebnis ist sein Grenzwert fuer Ω → ∞
([[opencivil.algebra.quotient#grenzwert|grenzwert]]). So rechnet auch ein statisch
unbestimmter, dehnstarrer Rahmen ohne Zwangsbedingung. Die Kraefte der
Stabenden kommen dabei aus dem ungekuerzten Zaehler ueber der
Determinante: `k·d` mit `k ∝ Ω` und `d → 0` ist erst im Grenzwert
endlich. Sind starre Teile unter sich statisch unbestimmt, teilen sie die
Kraft, als waeren sie gleich steif.

## Inhalt

### symbol

```python
def symbol(zeichen: str) -> Polynom
```

Das Zeichen als Polynom – der Zwang als 1.

### anteil

```python
def anteil(wert: Quotient, zeichen: str) -> Quotient
```

Was ein Ergebnis im Zeichen `zeichen` hat – ein Bruch in den
Verhaeltnissen allein: der Faktor vor q, F oder M, oder was ohne sie
dasteht, der Zwang.

### _zaehler_im_zeichen

```python
def _zaehler_im_zeichen(zaehler: Polynom, zeichen: str) -> Polynom
```

Der Teil eines Zaehlers im Zeichen `zeichen` – die Zeichen stehen linear darin.

### zahlwert

```python
def zahlwert(wert: Quotient, art: str, werte: Mapping[str, float]) -> float
```

Ein Ergebnis der Art `art` ([[opencivil.analytisch.rechnung#Konstanten|EINHEIT_DER_ART]]) als Kommazahl, mit
Werten fuer die Zeichen `L`, `EI`, `EA`, `k`, `k_φ`, `q`,
`F` und `M` – zum Zeichnen und fuer die Gegenprobe mit dem
Balkensystem, nie fuer eine Rechnung.

### Ort

```python
@dataclass
class Ort
```

Ein Knoten, an dem ein Stab haengt – mit seinen Lagern und Unbekannten.

- `name: str`
- `x: Fraction`
- `z: Fraction`
- `fest: List[bool] = field(default_factory=lambda: [False, False, False])` – Je Richtung (x, z, φ), ob ein Lager sie festhaelt.
- `feder: List[Fraction] = field(default_factory=lambda: [Fraction(0)] * 3)` – Je Richtung die Feder: Vielfache von k, k und k_φ.
- `steif: bool = False` – Ob ein starr angeschlossener Stab oder eine Drehfeder die Drehung haelt.
- `index: List[Optional[int]] = field(default_factory=lambda: [None, None, None])` – Je Richtung die Nummer ihrer Unbekannten – `None`, wo keine ist.

#### Ort.offen

```python
@property
def offen(self) -> bool
```

Ob seine Drehung gestrichen ist: nichts haelt sie, auch kein Lager.

#### Ort.gehalten

```python
@property
def gehalten(self) -> bool
```

Ob hier eine Lagerkraft entsteht: etwas Festes oder eine Feder.

### Teilstab

```python
@dataclass
class Teilstab
```

Ein Stueck eines Stabs zwischen zwei Orten, in Vielfachen von L.

- `stab: Stab`
- `nummer: int`
- `a: Ort`
- `b: Ort`
- `t0: Fraction`
- `t1: Fraction` – Wo es auf dem Stab liegt, als Anteil seiner Laenge.
- `x0: Zahl_`
- `L: Zahl_`
- `c: Zahl_`
- `s: Zahl_` – Die Richtung des Stabs im System: `(cos, sin)`.
- `gelenk_a: bool = False`
- `gelenk_b: bool = False`
- `EA: Polynom = NULL`
- `EI: Polynom = NULL` – Ohne Einheiten: `a·α` und `c` – oder Ω fuer unendlich.
- `gelenkindex: Dict[str, int] = field(default_factory=dict)`
- `abbildung: List[List[Tuple[int, Zahl_]]] = field(default_factory=list)` – Je Verschiebung eines Endes `(u, v, θ)` in seinen Achsen, wie sie an den Unbekannten haengt.
- `k: List[List[Polynom]] = field(default_factory=list)`

#### Teilstab.x1

```python
@property
def x1(self) -> Zahl_
```

### Teilergebnis

```python
@dataclass
class Teilergebnis
```

Was ein Teilstab in einem Fall tut – in seinen Achsen.

- `teil: Teilstab`
- `lasten: List[st.Teillast]` – Seine Lasten, die Werte in den Zeichen.
- `s: List[Quotient]` – Die Kraefte auf seine Enden: `k·d − f`.
- `d: List[Quotient]` – Die Verschiebungen seiner Enden.

### Fall

```python
@dataclass
class Fall
```

Ein Lastfall oder eine Kombination, gerechnet – alles Formeln.

- `name: str`
- `kombination: bool`
- `verschiebungen: Dict[str, Tuple[Quotient, Quotient, Optional[Quotient]]]` – Je Knoten `(u_x, u_z, φ)`; `φ` ist `None`, wo die Drehung gestrichen ist.
- `teile: List[Teilergebnis]`
- `verlaeufe: Dict[str, List[Intervall]]` – Je Stab seine Intervalle, vom Anfang zum Ende.
- `lagerkraefte: Dict[str, Tuple[Quotient, Quotient, Quotient]]` – Je gehaltenen Knoten `(R_x, R_z, M)`, auf das Tragwerk wirkend.
- `lastsumme: Tuple[Quotient, Quotient, Quotient]`
- `gleichgewicht: Tuple[Quotient, Quotient, Quotient]` – Was in den Summen der Kraefte und der Momente um den Ursprung bleibt – genau null.
- `vorgegeben: Dict[str, Tuple[Fraction, Fraction, Fraction]] = field(default_factory=dict)` – Je Knoten, dessen Lager sich verschiebt: `(u_x, u_z, φ)` in L und rad.

### Ergebnis

```python
@dataclass
class Ergebnis
```

- `vereinfachung: Vereinfachung`
- `meldungen: List[Meldung] = field(default_factory=list)`
- `orte: Dict[str, Ort] = field(default_factory=dict)`
- `teilstaebe: List[Teilstab] = field(default_factory=list)`
- `unbekannte: List[str] = field(default_factory=list)` – Je Unbekannte ein Name, fuer die Herleitung: `u_x(K1)`, `φ(K2)`, `φ(S3, Ende)`.
- `K: List[Dict[int, Polynom]] = field(default_factory=list)` – Die Steifigkeitsmatrix ohne Einheiten, je Zeile duenn.
- `rechte_seiten: Dict[str, Dict[str, Dict[int, Quotient]]] = field(default_factory=dict)` – Je Fall und Zeichen die rechte Seite, duenn.
- `nenner: Polynom = EINS` – Die Determinante, bis auf einen Faktor: der Nenner jeder Loesung vor dem Kuerzen.
- `faelle: List[Fall] = field(default_factory=list)`
- `beweglich: List[str] = field(default_factory=list)` – Was sich ohne Widerstand bewegt, wenn das System beweglich ist.

#### Ergebnis.gueltig

```python
@property
def gueltig(self) -> bool
```

#### Ergebnis.unendlich

```python
@property
def unendlich(self) -> bool
```

Ob ein Stab unendlich steif ist – dann ist jedes Ergebnis ein Grenzwert.

#### Ergebnis.fall

```python
def fall(self, name: str) -> Fall
```

#### Ergebnis.unbestimmt

```python
def unbestimmt(self) -> List[str]
```

Die Knoten, deren Drehung gestrichen ist.

### rechnen

```python
def rechnen(system: System) -> Ergebnis
```

Das System, gerechnet – oder, wo das nicht geht, die Meldungen dazu.

### _Rechts

```python
@dataclass
class _Rechts
```

Was ein Fall auf die rechten Seiten gibt, und was die Auswertung davon wieder braucht.

- `fall: Lastfall`
- `kombination: bool`
- `F: Dict[str, Dict[int, Quotient]]` – Je Zeichen die rechte Seite.
- `lasten: Dict[int, Dict[str, List[st.Teillast]]]` – Je Teilstab (Nummer in der Liste) und Zeichen seine Lasten, die Werte Zahlen.
- `f: Dict[int, Dict[str, List[Quotient]]]` – Ebenso ihre arbeitsgleichen Knotenkraefte.
- `d0: Dict[int, List[Zahl_]]` – Je Teilstab, den ein Lager verschiebt, die Verschiebungen seiner Enden.
- `knotenlasten: Dict[str, Tuple[Quotient, Quotient, Quotient]]` – Je Ort die Lasten in den Zeichen: `(F_x, F_z, M)`.
- `vorgegeben: Dict[str, Tuple[Fraction, Fraction, Fraction]]`

### _stelle_auf

```python
def _stelle_auf(a, b, p) -> Optional[Fraction]
```

Wo `p` auf der Strecke a-b liegt, als Anteil ihrer Laenge – `None`, wenn daneben oder an einem Ende.

### _kreuzen

```python
def _kreuzen(p1, p2, q1, q2) -> bool
```

Ob sich die Strecken p1-p2 und q1-q2 im Innern beider treffen – genau.

### _richtung

```python
def _richtung(richtung: Lastrichtung, c, s) -> Tuple[Zahl_, Zahl_]
```

`(p_x, p_y)` in den Achsen des Stabs (y links) je Einheit einer Last in dieser Richtung.

### _geometrie

```python
def _geometrie(a: Knoten, b: Knoten) -> _Geometrie
```

Laenge und Richtung des Stabs von `a` nach `b`, genau –
[[opencivil.algebra.zahl#ZuFein|ZuFein]], wo die Wurzel nicht geht.

### _lokal

```python
def _lokal(last: Stablast, geometrie: _Geometrie, vereinfachung: Vereinfachung) -> Union[str, Tuple[str, List[st.Teillast]]]
```

Eine Last in den Achsen ihres Stabs (`geometrie`), ueber seine ganze
Laenge gezaehlt – mit dem Zeichen, in dem sie gerechnet wird, die Werte
Zahlen. Oder ein Satz, warum nicht.

### _mal

```python
def _mal(last: st.Teillast, faktor: Polynom) -> st.Teillast
```

Die Last mit ihrem Zeichen: jeder Wert mal `faktor`.

### _ende

```python
def _ende(t: Teilstab, ende: str) -> List[List[Tuple[int, Zahl_]]]
```

Wie `u`, `v` und `θ` eines Stabendes an den Unbekannten haengen.

### _vorgegeben_lokal

```python
def _vorgegeben_lokal(t: Teilstab, vorgegeben: Dict[str, Tuple[Fraction, Fraction, Fraction]]) -> List[Zahl_]
```

Die Verschiebungen seiner Enden, die die Lager vorgeben, in seinen Achsen
– nur was fest gehalten ist: eine Feder gibt ihren Fusspunkt vor, nicht
den Ort. Ein Gelenkende dreht sich frei.

### _im_system

```python
def _im_system(t: Teilstab, su, sv)
```

Eine Kraft `(s_u, s_v)` in den Achsen des Stabs als `(F_x, F_z)` im System.

### _addiere

```python
def _addiere(summe: List[Quotient], x, z, fx, fz, m) -> None
```

Kraft `(fx, fz)` am Punkt `(x, z)` und Moment `m` zur Summe: Kraft und Moment um den Ursprung.

### _bewegung

```python
def _bewegung(K: Sequence[Dict[int, Polynom]], n: int, werte: Dict[str, int]) -> List[Koeffizient]
```

Ein `x ≠ 0` mit `K·x = 0`, die Veraenderlichen eingesetzt – genau,
nach Gauss-Jordan: die erste Spalte ohne Pivot ist frei.


## Konstanten

- `ZWANG = ''` – Das Zeichen des Zwangs aus Lagerverschiebungen: keines.
- `ZEICHEN = ('q', 'F', 'M', ZWANG)` – Die Zeichen, je eine rechte Seite: die Lasten und der Zwang.
- `GRENZE = 4000` – So viele Glieder darf ein Ausdruck unterwegs haben – mehr, und die Seite wartete zu lange ([[opencivil.algebra.gauss#ZuGross|ZuGross]]).
- `RICHTUNGEN = ('x', 'z', 'φ')` – Die Richtungen eines Knotens: Verschiebung in x und z, Drehung.
- `ZU_GROSS = T('Zu gross für allgemeine Formeln – unter «Vereinfachen» eine Bezugs…`
- `EINHEIT_DER_ZEICHEN = {'q': ('q', 1, 0), 'F': ('F', 0, 0), 'M': ('M', -1, 0), ZWANG: ('', -…` – Je Zeichen, wofuer es ohne Einheiten steht: `(Zeichen, Potenz von L, Potenz von EI)` – q fuer q·L, M fuer M/L, der Zwang fuer EI/L² (DIE ZEICHEN DER LASTEN).
- `EINHEIT_DER_ART = {'kraft': (0, 0), 'moment': (1, 0), 'verschiebung': (3, -1), 'verdreh…` – Je Art eines Ergebnisses, womit es aus einer Kraft wird: `(Potenz von L, Potenz von EI)`.
- `_Geometrie = Tuple[Koeffizient, Koeffizient, Koeffizient]` – Laenge und Richtung eines Stabs: `(L, cos, sin)`, genau.

## Braucht

- [[opencivil.algebra]]
- [[opencivil.analytisch.modell]]
- [[opencivil.analytisch.verlauf]]
- [[opencivil.core.sprache]]
- [[opencivil.stabwerk.matrix]]
- [[opencivil.stabwerk.modell]]
- [[opencivil.stabwerk.stab]]
- [[opencivil.stabwerk.system]]
- [[opencivil.stabwerk.verlauf]]

## Gebraucht von

- [[opencivil.analytisch.darstellung]]
- [[opencivil.analytisch.herleitung]]
- [[opencivil.analytisch.werk]]
- [[opencivil.web.analytischdaten]]
