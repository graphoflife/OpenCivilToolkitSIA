---
erzeugt: f4ed26fdcd5a
art: modul
tags: [modul]
---
> [!abstract] opencivil/stabwerk/felder.py
> die Felder, ueber die sich ein Balken durchbiegt.
> Paket [[opencivil.stabwerk]] · [Quelltext](../../opencivil/stabwerk/felder.py)

## VERANTWORTUNG

Von wo bis wo eine Durchbiegung gemessen wird. Die Norm misst gegenueber den
Auflagern (SIA 262:2025, 4.4.3.1.1), beim Kragarm ueber die doppelte Laenge
(SIA 260:2013, 1.2.2); ein Stab des Systems ist aber nur, was zwischen zwei
Knoten gezeichnet wurde. Bis 2026-12-22 mass jeder Stab gegen die Gerade
zwischen seinen Enden: ein Balken von 6 m mit einem Knoten in der Mitte zeigte
1.60 statt 7.44 mm, und am Kragarm fiel die Spitze weg.


## DIE FLUCHT

Teilstaebe, die an einem Ort in einer Flucht stossen, sind ein Balken, auch
durch ein Gelenk ([[opencivil.stabwerk.felder#fluchten|fluchten]]). Ein Knick beendet die Flucht: ein Bogen
aus geraden Stuecken misst jedes Stueck fuer sich.


## WO EIN FELD ENDEN KANN (nach Vorgabe, nicht nachgeschlagen)

An einem Lager, das quer haelt, und an einem Knoten, an dem noch ein anderer
Stab haengt. Ob der traegt oder getragen wird, sieht man ihm nicht an: eine
Stuetze unter dem Balken und eine, die auf ihm steht, sind derselbe Strich.
Darum kommen mehrere Felder in Frage, auch ueber solche Knoten hinweg, aber
nie ueber ein festes Lager. Es gilt das mit dem kleinsten `L/|f|`, also die
strengste Lesart: unter einer Stuetze, die traegt, das Feld bis zu ihr, unter
einer, die nur lastet, das ganze.


## DER KRAGARM

Haelt das Ende einer Flucht nichts – kein Lager, und auch ueber die anderen
Staebe kommt man von dort zu keinem –, zaehlt die Verschiebung gegenueber dem
letzten Halt, samt dessen Drehung, und `L` ist die doppelte Laenge. Auf
einer Bettung kragt nichts aus.

Haelt eine Flucht gar nichts, etwa auf einer Bettung, gilt wie zuvor die
Gerade zwischen ihren Enden, ohne `L/|f|`.

## Inhalt

### Feld

```python
@dataclass(frozen=True)
class Feld
```

Von wo bis wo gemessen wird.

- `staebe: Tuple[str, ...]` – Die Staebe, ueber die es reicht, der Reihe nach.
- `laenge: float` – Die Laenge, auf die sich `L/|f|` bezieht, in m – beim Kragarm die doppelte. Null: keine.
- `kragarm: bool = False`

#### Feld.name

```python
@property
def name(self) -> str
```

«S1» oder «S1–S3» – der erste und der letzte Stab.

#### Feld.verhaeltnis

```python
def verhaeltnis(self, f: float) -> Optional[float]
```

`L/|f|` – `None` ohne Laenge oder ohne Durchbiegung.

### Halt

```python
@dataclass
class Halt
```

Ein Ort der Flucht, an dem ein Feld enden kann.

- `s: float`
- `ort: Any`
- `traegt: bool` – Ob er fuer sich haelt: ein Lager, oder ein Stab, ueber den man zu einem kommt.
- `trennt: bool` – Ob kein Feld ueber ihn hinweg reicht.

### Glied

```python
@dataclass
class Glied
```

Ein Teilstab in seiner Flucht: von `s0` bis `s1`, gegen sie gezeichnet mit `umgekehrt`.

- `teil: Any`
- `s0: float`
- `s1: float`
- `umgekehrt: bool`

#### Glied.x

```python
def x(self, s: float) -> float
```

Die Stelle `s` der Flucht, in x des Stabs.

### Flucht

```python
@dataclass
class Flucht
```

Ein gerader Balken aus Teilstaeben, der Reihe nach.

- `glieder: List[Glied]`
- `quer: Tuple[Vektor, ...]` – Die Richtungen, in denen er sich durchbiegt: y und z seines ersten Stabs.
- `halte: Tuple[List[Halt], ...] = ()` – Je Richtung, wo ein Feld enden kann.

#### Flucht.L

```python
@property
def L(self) -> float
```

### _richtung_weg

```python
def _richtung_weg(teil: Any, ort: Any) -> Vektor
```

Die Richtung des Teilstabs von diesem seiner Enden weg.

### _nachbarn

```python
def _nachbarn(teile: Sequence[Any]) -> Dict[Tuple[int, str], int]
```

Je Teilstab und Ort der, der dort in seiner Flucht weitergeht – zuerst
der desselben Stabs, sonst der geradeste.

### fluchten

```python
def fluchten(teile: Sequence[Any]) -> List[Flucht]
```

Die geraden Balken eines Systems, aus seinen Teilstaeben – fuer jeden Fall dieselben.

### _orte

```python
def _orte(flucht: Flucht) -> List[Tuple[float, Any]]
```

Die Orte der Flucht mit ihrer Stelle, der Reihe nach.

### _anteil

```python
def _anteil(ort: Any, n: Vektor) -> float
```

Wie sehr ein Ort in der Richtung `n` festgehalten ist, 0 bis 1.

### _halte

```python
def _halte(flucht: Flucht, teile: Sequence[Any], eigene: Set[int]) -> Tuple[List[Halt], ...]
```

Je Richtung quer die Orte, an denen ein Feld enden kann.

### _Kandidat

```python
@dataclass
class _Kandidat
```

Ein Feld, das in Frage kommt: gemessen gegen die Gerade von `ua` nach `ub`.

- `s0: float`
- `s1: float`
- `ua: Vektor`
- `ub: Vektor`
- `laenge: float`
- `kragarm: bool = False`

#### _Kandidat.bezug

```python
def bezug(self, s: float) -> Vektor
```

### _bewegung

```python
def _bewegung(verlauf: Any, teil: Any, x: float) -> Vektor
```

Die Verschiebung eines Stabs an der Stelle `x` im System.

### _in_frage

```python
def _in_frage(flucht: Flucht, halte: Sequence[Halt], bei: Mapping[float, Vektor]) -> List[_Kandidat]
```

Die Felder, die in dieser Richtung in Frage kommen.

### _gewaehlt

```python
def _gewaehlt(kandidaten: List[_Kandidat], proben: Sequence[Tuple[float, float]], n: Vektor, L: float) -> List[_Kandidat]
```

Aus den Feldern die, die gelten: das strengste zuerst, dann das strengste
von denen, die daneben noch Platz haben. Wo sich keines durchbiegt, das
kuerzeste.

### felder_messen

```python
def felder_messen(alle: Sequence[Flucht], verlaeufe: Mapping[str, Any]) -> None
```

Setzt in jedem Intervall der Verlaeufe, wogegen die Durchbiegung in y und
in z zaehlt ([[opencivil.stabwerk.verlauf#Bezug|Bezug]]), und ihr Feld.

### _aufgefuellt

```python
def _aufgefuellt(felder: List[_Kandidat], flucht: Flucht, bei: Mapping[float, Vektor]) -> List[Tuple[_Kandidat, Feld]]
```

Die Felder mit ihren Staeben – und was keines deckt, gegen die Gerade zwischen seinen Enden.

### Feldwert

```python
@dataclass(frozen=True)
class Feldwert
```

Die groesste Durchbiegung eines Felds: in welcher Groesse, an welchem Stab, wo und wie gross.

- `feld: Feld`
- `groesse: str` – `f_y` oder `f_z`.
- `stab: str`
- `x: float`
- `wert: float`

#### Feldwert.verhaeltnis

```python
@property
def verhaeltnis(self) -> Optional[float]
```

### feldwerte

```python
def feldwerte(verlaeufe: Mapping[str, Any], groessen: Sequence[str]) -> List[Feldwert]
```

Je Feld und Durchbiegung ihr groesster Wert, die strengste Schlankheit
zuerst – ohne die Felder, die sich kaum durchbiegen ([[opencivil.stabwerk.felder#Konstanten|ZEIGT]]).


## Konstanten

- `FLUCHT = math.cos(math.radians(0.1))` – Wie weit zwei Staebe von einer Geraden abweichen duerfen, um noch in einer Flucht zu liegen: ein Zehntel Grad, als Cosinus.
- `ABSCHNITTE = 6` – Ueber wie viele Abschnitte ein Feld hoechstens reicht, ausser dem ganzen Balken zwischen zwei Lagern – damit ein langer Fachwerkgurt nicht jedes Paar seiner Knoten durchrechnet.
- `PROBEN = 6` – Proben je Intervall, um die Felder zu vergleichen. Die Durchbiegung selbst kommt danach genau, aus den Polynomen.
- `KEINE = 1e-09` – Unter dieser Durchbiegung in m ist `L/|f|` nur Rundung.
- `ZEIGT = 5e-06` – Unter dieser Durchbiegung in m steht ein Feld nicht in der Tabelle – sie zeigte 0.00 mm.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.stabwerk.raum]]
- [[opencivil.stabwerk.verlauf]]

## Gebraucht von

- [[opencivil.stabwerk.herleitung]]
- [[opencivil.stabwerk.rechnung]]
- [[opencivil.stabwerk.umhuellende]]
- [[opencivil.web.balkendaten]]
