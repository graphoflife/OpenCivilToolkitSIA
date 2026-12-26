---
erzeugt: 13d49d8bb321
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/koecher.py
> eine Stütze, die in einem Köcher aus Beton steckt.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/koecher.py)

## VERANTWORTUNG

Was dazu gehört ([[opencivil.verbindungen.koecher#Koecher|Koecher]]), was darin wirkt ([[opencivil.verbindungen.koecher#gleichgewicht|gleichgewicht]]) und
wie tief die Stütze stecken soll ([[opencivil.verbindungen.koecher#tiefenbeiwert|tiefenbeiwert]]). Davon lesen die
Nachweise ([[opencivil.verbindungen.nachweise_koecher|.nachweise_koecher]]).


## DAS GLEICHGEWICHT

Die Stütze will sich im Köcher drehen. Oben drückt sie auf der einen Seite gegen
die Wand, unten auf der anderen: `H_o · z` hält M und die Querkraft V, `H_u`
ist der Unterschied zu V. Der Druck oben verteilt sich auf `t/3`, seine Mitte
liegt also `t/6` unter dem Rand.

- **Glatte Schalung:** unten dasselbe, die Mitte `t/6` über dem Fuss; `z = 2/3 · t`.
- **Raue Schalung:** die Stütze, der Verguss und der Köcher wirken zusammen, und
  die untere Kraft geht am Fuss in die Fundamentplatte; `z = 5/6 · t`.

Die Kraft oben hebt der Köcher in seinen zwei Längswänden ab: liegende Ringe
ziehen sie zur anderen Seite, eine schräge Strebe bringt sie nach unten, und
senkrechte Stäbe halten sie dort: `Z_v = H_o · tan α`.


## NACH VORGABE, NICHT NACHGESCHLAGEN

Alles hier ist nach Leonhardt und Mönnig, Teil 3, gelesen im Handbuch des
Programms FD+ von FRILO; keine Norm des SIA regelt den Köcher.


## EINHEITEN

SI-Basis.

## Inhalt

### Schalung

```python
class Schalung(Wahl)
```

Wie die Flächen der Stütze und des Köchers sind, die am Verguss liegen.

- `GLATT = ('glatt', beschriftung(T('Glatt')), T('Im Zweifel: der Verguss gibt n…`
- `RAU = ('rau', beschriftung(T('Rau')), T('Beide Flächen sind verzahnt, etwa …`

### Koecher

```python
@dataclass(frozen=True)
class Koecher
```

Die Masse, von denen die Nachweise lesen, und was die Betone tragen.

- `h: float` – Die Stütze in der Richtung von V.
- `b: float`
- `t: float` – Wie tief sie steckt.
- `d_w: float`
- `t_m: float`
- `schalung: Schalung`
- `n_o: int`
- `n_u: int` – Ringe oben und unten; unten nur bei glatter Schalung.
- `D_r: float`
- `c: float`
- `n_v: int` – Senkrechte Stäbe auf der gezogenen Seite.
- `D_v: float`
- `f_m: float = 0.0` – Was im Verguss drücken darf: er selbst oder der Beton.
- `f_cd: float = 0.0`
- `f_c: float = 0.0` – Und der Beton in der Strebe.

#### Koecher.glatt

```python
@property
def glatt(self) -> bool
```

#### Koecher.a_0

```python
@property
def a_0(self) -> float
```

Der Köcher aussen, in der Richtung von V.

#### Koecher.b_0

```python
@property
def b_0(self) -> float
```

Und quer dazu.

#### Koecher.h_o

```python
@property
def h_o(self) -> float
```

Auf dieser Höhe drückt die Stütze oben.

#### Koecher.z

```python
@property
def z(self) -> float
```

#### Koecher.z_h

```python
@property
def z_h(self) -> float
```

Der Hebelarm der senkrechten Stäbe.

#### Koecher.tan_alpha

```python
@property
def tan_alpha(self) -> float
```

Wie steil die Strebe steht.

#### Koecher.flaeche

```python
@staticmethod
def flaeche(D: float) -> float
```

#### Koecher.d_r

```python
@property
def d_r(self) -> float
```

Von innen bis zum Ring, aussen in der Querwand.

#### Koecher.ringabstand

```python
def ringabstand(self, n: int) -> float
```

Der Abstand der Achsen von `n` Ringen auf der Höhe, auf der sie wirken.

### Koecherkraefte

```python
class Koecherkraefte(NamedTuple)
```

Was in einer Kombination wirkt, N und Nm.

- `N: float` – Druck positiv.
- `V: float`
- `M: float`
- `H_o: float`
- `H_u: float`
- `Z_v: float`

### gleichgewicht

```python
def gleichgewicht(k: Koecher, N: float, V: float, M: float) -> Koecherkraefte
```

`N` als Druck positiv; V und M drehen im gleichen Sinn, was ungünstig ist.

### ausmitte

```python
def ausmitte(k: Koecher, w: Koecherkraefte) -> Optional[float]
```

M/(N · h) – nichts, wo keine Normalkraft drückt und doch etwas dreht.

### tiefenbeiwert

```python
def tiefenbeiwert(k: Koecher, e: Optional[float]) -> float
```

Wie tief die Stütze stecken soll, bezogen auf h.


## Konstanten

- `AUSMITTEN = (0.15, 2.0)` – Bis zu dieser Ausmitte M/(N · h) reicht die kleine Tiefe, ab der zweiten braucht es die grosse.
- `TIEFEN = (1.5, 2.0)` – Die Tiefe dazu, bezogen auf die Höhe h der Stütze.
- `GLATT_TIEFER = 1.4` – Um so viel tiefer steckt sie in einer glatten Schalung.
- `TIEFE_AB = 0.5` – So tief steckt eine Stütze mindestens, m.
- `HEBEL = 0.85` – Wo in der Breite a_0 des Köchers die Strebe unten drückt, von der gezogenen Seite aus.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]

## Gebraucht von

- [[opencivil.projekt.verbindung_beton]]
- [[opencivil.verbindungen.arten.koecher]]
- [[opencivil.verbindungen.arten.koecher_bild]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.nachweise_koecher]]
- [[opencivil.web.verbindungsdaten]]
