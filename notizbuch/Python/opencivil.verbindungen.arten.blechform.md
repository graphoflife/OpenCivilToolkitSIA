---
erzeugt: fc26d0416dcd
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/blechform.py
> das Knotenblech, an dem ein Stab sitzt.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/blechform.py)

## VERANTWORTUNG

Was ein Knotenblech ist, welcher Stab auch daran sitzt – ein Winkel mit
Schrauben ([[opencivil.verbindungen.arten.knotenblech|.knotenblech]]) oder ein Rohr mit Nähten ([[opencivil.verbindungen.arten.rohr|.rohr]]): seine
Zahlen, sein Umriss, die Naht am Gurt oder an der Stütze, was N in ihr bewirkt
und wie es an einer Stütze zieht.


## DIE FORM

x längs des Stabs, null, wo seine Systemlinie die Naht trifft, zum Stab hin;
z quer dazu nach oben, null auf der Systemlinie. Die Naht läuft unter dem
Winkel α durch den Nullpunkt; ihre Mitte liegt e_N daneben. Zwischen ihr und
dem Ende des Blechs sind die Ränder gerade.


## WIE BREIT ES TRÄGT (nach Vorgabe, nicht nachgeschlagen)

Die Kraft breitet sich im Blech unter 30° aus, höchstens bis zum näheren Rand.
Die SIA 263 verlangt ein Tragmodell im Gleichgewicht (5.4.1.8), nennt aber
keine Breite.


## EINHEITEN

SI-Basis.

## Inhalt

### blechfelder

```python
def blechfelder() -> List[Feld]
```

Die Zahlen des Knotenblechs und seiner Naht.

### Blechform

```python
class Blechform
```

Das Knotenblech in der Form eines Anschlusses. Sie hat die Felder `b_K`, `alpha`,
`l_K`, `e_N`, `a` und `t`, und dazu, was der Stab bestimmt.

- `b_K: float`
- `alpha: float`
- `l_K: float`
- `e_N: float`
- `a: float`
- `t: float`

#### Blechform.ende

```python
@property
def ende(self) -> float
```

Wo das Blech endet.

#### Blechform.mitte

```python
@property
def mitte(self) -> float
```

Wie weit die Mitte des Blechs an seinem Ende über der Systemlinie liegt.

#### Blechform.auf_der_naht

```python
def auf_der_naht(self, s: float) -> Punkt
```

Der Punkt der Naht, `s` vom Nullpunkt.

#### Blechform.umriss

```python
@property
def umriss(self) -> List[Punkt]
```

Das Knotenblech: unten an der Naht, unten und oben am Ende, oben an der Naht.

#### Blechform.passt

```python
@property
def passt(self) -> bool
```

Ob das Blech neben dem Stab von der Naht bis zu seinem Ende reicht.

#### Blechform.raender

```python
def raender(self, x: float) -> Tuple[float, float]
```

Bei `x` von der Mitte quer zum Stab zu den beiden Rändern des Blechs.

#### Blechform.nahtpaar

```python
@property
def nahtpaar(self) -> Nahtpaar
```

#### Blechform.in_der_naht

```python
def in_der_naht(self, N: float) -> Schnittkraefte
```

Was N im Stab an der Naht bewirkt: ihr N quer zu ihr, V längs.

#### Blechform.an_der_stuetze

```python
def an_der_stuetze(self) -> Knotenanschluss
```

N wirkt längs des Stabs durch den Punkt, wo seine Systemlinie die Naht trifft.


## Konstanten

- `AUSBREITUNG = math.radians(30.0)` – Unter diesem Winkel breitet sich die Kraft im Knotenblech aus – siehe Dateikopf.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.core.vorgaben]]
- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.bausteine]]
- [[opencivil.verbindungen.gruppe]]
- [[opencivil.verbindungen.stuetzenknoten]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.blechform_bild]]
- [[opencivil.verbindungen.arten.knotenblech]]
- [[opencivil.verbindungen.arten.rohr]]
