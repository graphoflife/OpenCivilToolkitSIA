---
erzeugt: 3b608a1c451f
art: modul
tags: [modul]
---
> [!abstract] opencivil/algebra/polynom.py
> Polynome in mehreren Veraenderlichen, exakt.
> Paket [[opencivil.algebra]] · [Quelltext](../../opencivil/algebra/polynom.py)

## VERANTWORTUNG

Was das Balkensystem analytisch rechnet, haengt an wenigen Veraenderlichen:
der Stelle ξ laengs eines Stabs, den Verhaeltnissen der Steifigkeiten wie
α = EA·L²/EI und Ω fuer eine unendliche. Ein [[opencivil.algebra.polynom#Polynom|Polynom]] ist eine
Summe von Koeffizienten ([[opencivil.algebra.zahl|zahl]]) mal Potenzen
davon; jede Veraenderliche ist ein Name.


## DIE MONOME

Ein Monom ist eine ganze Zahl: je Veraenderliche ein Feld von 16 Bit mit
ihrem Exponenten, die Felder in der Folge, in der die Namen zuerst
vorkamen; 0 ist die Eins. Malnehmen ist dann Addieren, und ob ein Monom in
einem anderen aufgeht, sagt eine Subtraktion: das oberste Bit jedes Felds
ist ein Waechter, den ein negativer Exponent loescht. Ein Exponent geht
darum nur bis [[opencivil.algebra.polynom#Konstanten|HOECHSTER_EXPONENT]]; was darueber kaeme, meldet ein
Fehler, statt still ins naechste Feld zu laufen.


## DIE ORDNUNG

Das Leitglied ist das lexikographisch groesste: zuerst zaehlt der Exponent
des im Alphabet ersten Namens, dann der des naechsten. Das ist eine
Monomordnung – das Leitglied eines Produkts ist das Produkt der
Leitglieder. [[opencivil.algebra.polynom#Polynom.normiert|Polynom.normiert]] macht ein Polynom zum Vertreter
aller seiner Vielfachen: ganze, teilerfremde Koeffizienten, der des
Leitglieds positiv; mit Wurzeln ist er eins. Zwei normierte Teiler, die
einander teilen, sind gleich. Nach dem Alphabet, nicht nach der Folge der
Felder: sonst haenge eine Formel davon ab, was vorher gerechnet wurde.


## GENAU TEILEN

[[opencivil.algebra.polynom#teilen|teilen]] teilt, wo es aufgeht, und sagt es sonst ([[opencivil.algebra.polynom#NichtTeilbar|NichtTeilbar]]).
Geht b in a auf, dann in jedem Rest a − q·b, und das Leitglied von b teilt
das des Rests. Teilt es das nicht, geht b nicht auf. Hier gilt die Ordnung
der Monome als Zahlen – auch eine Monomordnung, und eine schnelle; der
Quotient ist derselbe.


## DER GROESSTE GEMEINSAME TEILER

[[opencivil.algebra.polynom#ggt|ggt]] rekursiv in den Veraenderlichen. Ein Polynom in x, mit
Koeffizienten in den uebrigen, hat einen Inhalt – den ggT dieser
Koeffizienten – und einen primitiven Teil. Der ggT zweier Polynome ist
der ggT ihrer Inhalte mal dem ihrer primitiven Teile, und diesen gibt die
Subresultantenfolge: Pseudoreste, je durch einen Faktor geteilt, der
sicher aufgeht, bis einer null ist; der davor ist er, primitiv gemacht.
Vorher faellt weg, was alle Glieder gemeinsam haben, ein Monom – oft ist
das schon alles.


## ERST DIE PROBE

Meist haben zwei Polynome keinen gemeinsamen Teiler, und die Restfolge
braucht lange, das zu zeigen. Schneller geht es an Bildern
([[opencivil.algebra.polynom#_teilerfremd|_teilerfremd]]): je Veraenderliche x die uebrigen durch ganze
Zahlen ersetzt, bleiben zwei Polynome in x allein. Ein gemeinsamer Teiler
mit Grad in x teilte beide Bilder, mit demselben Grad, solange kein
Leitkoeffizient verschwindet – haben die Bilder keinen, hat der Teiler den
Grad null in x. Gilt das fuer jede Veraenderliche, ist er eine Zahl:
sicher, nicht nur wahrscheinlich. Teilen die Bilder einander doch, sagt die
Probe nichts, und die Restfolge rechnet.


## IN EINER VERAENDERLICHEN

rechnen Produkt, Teilen und ggT dicht, auf Listen der Koeffizienten: dort
liegt fast die ganze Zeit eines allgemeinen Gleichungssystems. Der ggT
laeuft dann auf ganzen Zahlen, je Schritt durch ihren ggT geteilt – ohne
das wuechsen sie mit jedem Schritt um ein Vielfaches.

## Inhalt

### _feld

```python
def _feld(name: str) -> int
```

Wo das Feld von `name` beginnt – ein neuer Name bekommt das naechste.

### _exponenten

```python
def _exponenten(m: Monom) -> List[Tuple[str, int]]
```

`(Name, Exponent)` je Veraenderliche des Monoms, nach Namen geordnet.

### _namen_in

```python
def _namen_in(o: int) -> List[str]
```

Die Namen der Felder, die in `o` nicht null sind.

### _ordnung

```python
def _ordnung(namen: Iterable[str]) -> Callable[[Monom], Tuple[int, ...]]
```

Der Schluessel DER ORDNUNG: die Exponenten nach dem Alphabet der Namen.

### _monom_ggt

```python
def _monom_ggt(a: Monom, b: Monom) -> Monom
```

Je Feld der kleinere Exponent.

### NichtTeilbar

```python
class NichtTeilbar(ArithmeticError)
```

Ein Polynom geht in einem anderen nicht auf.

### Polynom

```python
class Polynom
```

`Σ c·m` – je Monom `m` ein Koeffizient `c` ungleich null.
Unveraenderlich: jede Rechnung gibt ein neues.

#### Polynom._roh

```python
@classmethod
def _roh(cls, terme: Dict[Monom, Koeffizient]) -> 'Polynom'
```

Aus Termen, die schon stimmen: keine Null.

#### Polynom.aus_koeffizient

```python
@classmethod
def aus_koeffizient(cls, c) -> 'Polynom'
```

Das konstante Polynom `c`.

#### Polynom.variable

```python
@classmethod
def variable(cls, name: str, exponent: int=1) -> 'Polynom'
```

#### Polynom.variablen

```python
@property
def variablen(self) -> FrozenSet[str]
```

#### Polynom.ist_konstant

```python
@property
def ist_konstant(self) -> bool
```

#### Polynom.konstante

```python
def konstante(self) -> Koeffizient
```

Der Wert eines konstanten Polynoms.

#### Polynom.grad

```python
def grad(self, name: Optional[str]=None) -> int
```

Der Grad in `name` – ohne Namen der ganze; −1 fuer null.

#### Polynom.reihe

```python
def reihe(self, name: str) -> List['Polynom']
```

`[p_0, p_1, …]` mit `p = Σ p_k·name^k` – die p_k ohne `name`; leer fuer null.

#### Polynom.aus_reihe

```python
@staticmethod
def aus_reihe(name: str, reihe: Sequence['Polynom']) -> 'Polynom'
```

`Σ reihe[k]·name^k`, die `reihe[k]` ohne `name` – die Umkehrung von [[opencivil.algebra.polynom#Polynom.reihe|reihe]].

#### Polynom.leitkoeffizient

```python
def leitkoeffizient(self, name: str) -> 'Polynom'
```

Der Koeffizient der hoechsten Potenz von `name` – ein Polynom in den uebrigen.

#### Polynom.glieder

```python
def glieder(self) -> List[Tuple[Dict[str, int], Koeffizient]]
```

Je Glied seine Exponenten nach Namen und sein Koeffizient – zum Schreiben.

#### Polynom.leitglied

```python
def leitglied(self) -> Tuple[Monom, Koeffizient]
```

Das lexikographisch groesste Glied (DIE ORDNUNG).

#### Polynom.normiert

```python
def normiert(self) -> 'Polynom'
```

Der Vertreter aller Vielfachen (DIE ORDNUNG): mal einem Bruch, so
dass die Koeffizienten ganz und teilerfremd sind, der des Leitglieds
positiv – mit Wurzeln durch diesen geteilt. Null bleibt null.

#### Polynom.sicheres_vorzeichen

```python
def sicheres_vorzeichen(self) -> Optional[int]
```

+1, wenn alle Koeffizienten positiv sind, −1, wenn alle negativ, 0
fuer null: so ist das Polynom fuer jeden positiven Wert seiner
Veraenderlichen. Sonst None, auch wo es feststuende.

#### Polynom.einsetzen

```python
def einsetzen(self, werte: Mapping[str, object]) -> 'Polynom'
```

Setzt Veraenderliche ein: je Name ein Koeffizient oder ein Polynom.

#### Polynom.wert

```python
def wert(self, werte: Mapping[str, object]) -> Koeffizient
```

Der genaue Wert, alle Veraenderlichen eingesetzt.

#### Polynom.zahlwert

```python
def zahlwert(self, werte: Mapping[str, float]) -> float
```

Der Wert als Kommazahl – zum Zeichnen, nie fuer eine Rechnung.

#### Polynom.ableitung

```python
def ableitung(self, name: str) -> 'Polynom'
```

#### Polynom.stammfunktion

```python
def stammfunktion(self, name: str) -> 'Polynom'
```

Die Stammfunktion in `name`, null bei `name = 0`.

### normierer

```python
def normierer(koeffizienten: Iterable[Koeffizient], leit: Koeffizient) -> Koeffizient
```

Der Faktor, der Koeffizienten ganz und teilerfremd macht, `leit`
positiv – mit einer Wurzel darunter `1/leit` (DIE ORDNUNG).

### _summe

```python
def _summe(a: Polynom, b: Polynom, vz: int) -> Polynom
```

`a + b` oder `a − b`.

### teilen

```python
def teilen(a: Polynom, b: Polynom) -> Polynom
```

`a/b`, wo b in a aufgeht – sonst [[opencivil.algebra.polynom#NichtTeilbar|NichtTeilbar]] (GENAU
TEILEN). Der Rest liegt in einem Haufen nach der Ordnung der Monome als
Zahlen: sein Leitglied ist immer das oberste.

### ggt

```python
def ggt(a: Polynom, b: Polynom) -> Polynom
```

Der groesste gemeinsame Teiler, normiert – `ggt(0, 0)` ist null.

### inhalt

```python
def inhalt(p: Polynom, name: str) -> Polynom
```

Der ggT der Koeffizienten von `p` in `name`, normiert – ein Polynom in den uebrigen.

### ggt_aller

```python
def ggt_aller(polynome: Iterable[Polynom]) -> Polynom
```

Der ggT vieler Polynome, normiert – null, wo alle null sind.

### _ggt

```python
def _ggt(a: Polynom, b: Polynom) -> Polynom
```

Der ggT zweier Polynome ungleich null, bis auf einen konstanten Faktor.
Er enthaelt nur Veraenderliche, die beide haben: hat eines welche, die
dem anderen fehlen, teilt er jeden seiner Koeffizienten nach ihnen –
so wird aus einem ggT in vielen Veraenderlichen einer in wenigen.

### _teilerfremd

```python
def _teilerfremd(a: Polynom, b: Polynom) -> bool
```

True, wo sicher ist, dass `a` und `b` keinen gemeinsamen Teiler
haben (ERST DIE PROBE) – False, wo es offen bleibt.

### _bild

```python
def _bild(p: Polynom, x: str, werte: Mapping[str, int]) -> Optional[List[Koeffizient]]
```

`p` als Polynom in `x` allein, jede andere Veraenderliche durch ihren
Wert ersetzt, eine ohne Wert durch 1 – None, wo sein Grad in `x` dabei
sinkt.

### _koeffizienten

```python
def _koeffizienten(p: Polynom, namen: Iterable[str]) -> List[Polynom]
```

Die Koeffizienten von `p` nach den Veraenderlichen `namen` – je
Potenzprodukt in ihnen eines, ein Polynom in den uebrigen. Ohne Namen
`p` selbst.

### _ohne_monom

```python
def _ohne_monom(p: Polynom) -> Tuple[Monom, Polynom]
```

Das Monom, das jedes Glied teilt, und was nach ihm bleibt.

### _ggt_primitiv

```python
def _ggt_primitiv(a: Polynom, b: Polynom) -> Polynom
```

Der ggT in der Veraenderlichen x, die im Alphabet zuletzt kommt, mit
Koeffizienten in den uebrigen: der ggT der Inhalte mal dem der
primitiven Teile, diesen ueber die Subresultantenfolge (Collins, 1967).
Sie teilt jeden Pseudorest durch g·h^δ, genau, statt durch seinen Inhalt
– der kostete je Schritt einen ggT in den uebrigen Veraenderlichen. In
einer Veraenderlichen allein dicht ([[opencivil.algebra.polynom#_ggt_einer|_ggt_einer]]).

### _inhalt

```python
def _inhalt(reihe: Sequence[Polynom]) -> Polynom
```

Der ggT der Glieder einer Reihe, bis auf einen Faktor – die kleinsten zuerst.

### _primitiv

```python
def _primitiv(reihe: Sequence[Polynom], inhalt_: Polynom) -> List[Polynom]
```

Die Reihe durch ihren Inhalt geteilt und dann normiert (DIE ORDNUNG) –
sonst wuechsen die Koeffizienten der Restfolge mit jedem Schritt um ein
Vielfaches.

### _pseudorest

```python
def _pseudorest(a: List[Polynom], b: List[Polynom]) -> List[Polynom]
```

Der Pseudorest von a durch b, beide als Reihe in x: der Rest von
`lc(b)^(δ+1)·a`, δ der Unterschied der Grade – ohne zu teilen. Leer,
wo er null ist.

### _einzige

```python
def _einzige(a: Polynom, b: Polynom) -> Optional[str]
```

Die eine Veraenderliche beider – None, wo es keine oder mehrere sind.

### _dicht

```python
def _dicht(p: Polynom, x: str) -> List[Koeffizient]
```

Die Koeffizienten eines Polynoms in `x` allein, `k[i]` vor `x^i`.

### _teilen_dicht

```python
def _teilen_dicht(a: Sequence[Koeffizient], b: Sequence[Koeffizient]) -> Optional[List[Koeffizient]]
```

`a/b`, wo es aufgeht – None sonst.

### _ggt_einer

```python
def _ggt_einer(a: List[Koeffizient], b: List[Koeffizient]) -> List[Koeffizient]
```

Der ggT zweier Polynome in einer Veraenderlichen, bis auf einen Faktor
(IN EINER VERAENDERLICHEN): rational die primitive Restfolge auf ganzen
Zahlen, mit Wurzeln euklidisch.

### _ganz

```python
def _ganz(k: Sequence[Koeffizient]) -> List[int]
```

Mal einem Bruch: ganze, teilerfremde Koeffizienten, der oberste positiv.

### _pseudorest_ganz

```python
def _pseudorest_ganz(a: List[int], b: List[int]) -> List[int]
```

Ein ganzzahliges Vielfaches des Rests von a durch b – leer, wo er null ist.

### rest_liste

```python
def rest_liste(a: Sequence[Koeffizient], b: Sequence[Koeffizient]) -> List[Koeffizient]
```

Der Rest von a durch b, beide als Liste ihrer Koeffizienten – leer, wo er null ist.


## Konstanten

- `Monom = int` – Ein Monom (DIE MONOME): je Veraenderliche ein Feld mit ihrem Exponenten.
- `_BITS = 16`
- `_FELD = (1 << _BITS) - 1`
- `HOECHSTER_EXPONENT = (1 << _BITS - 1) - 1` – Der groesste Exponent einer Veraenderlichen – das oberste Bit des Felds ist der Waechter.
- `_NAMEN = []`
- `_VERSCHIEBUNG = {}`
- `_WAECHTER = 0`
- `NULL = Polynom._roh({})`
- `EINS = Polynom._roh({0: 1})`
- `_PUNKT = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67,…` – Was [[opencivil.algebra.polynom#_teilerfremd|_teilerfremd]] fuer die uebrigen Veraenderlichen einsetzt, nach dem Alphabet.

## Braucht

- [[opencivil.algebra.zahl]]
- [[opencivil.core.sprache]]

## Gebraucht von

- [[opencivil.algebra]]
- [[opencivil.algebra.gauss]]
- [[opencivil.algebra.nullstellen]]
- [[opencivil.algebra.quotient]]
