---
erzeugt: d58e5d161a0e
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/ankerplatte.py
> woraus eine Ankerplatte für ihre Nachweise besteht.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/ankerplatte.py)

## VERANTWORTUNG

Das angeschweisste Blech mit seinen Nähten wie an jedem Blech
([[opencivil.verbindungen.bausteine#Bausteine|Bausteine]]), dazu die Platte, ihre
Kopfbolzen und der Beton ([[opencivil.verbindungen.ankerplatte#Ankerplatte|Ankerplatte]]), und wie sich V, N und das Moment
aus der Ausmitte auf Bolzen und Druck verteilen ([[opencivil.verbindungen.ankerplatte#gleichgewicht|gleichgewicht]]).


## DAS MODELL (nach Vorgabe, nicht nachgeschlagen)

Die Platte dreht sich um das Ende des Blechs auf der einen Seite. Dort drückt ein
Streifen: so breit wie das Blech und beidseits so weit, wie die Platte elastisch
trägt, und von dort zur Mitte hin so hoch, wie es das Gleichgewicht braucht, mit
f_cd. Auf der anderen Seite zieht eine Reihe Bolzen. Drückt nichts, ziehen beide
Reihen. V teilen sich alle Bolzen; Reibung zählt nicht.


## SEITEN

Zeigt V nach unten, zieht es oben und drückt es unten; der untere Rand des Betons
ist dann der, zu dem V hin drückt. Zeigt V nach oben, ist es umgekehrt.


## EINHEITEN

SI-Basis.

## Inhalt

### Ankerplatte

```python
@dataclass(frozen=True, kw_only=True)
class Ankerplatte(Bausteine)
```

Die Bausteine einer Ankerplatte mit zwei Reihen Kopfbolzen.

- `bolzen: Bolzenbild`
- `rand: Betonrand`
- `m: float` – Vom Blech zu den nächsten Bolzen: so weit kragt die Platte aus.
- `hebel: float` – Die Hebelarme der Bolzen einer Seite, zusammengezählt.
- `b_t: float` – Wie breit die Platte neben dem Blech den Zug einer Reihe trägt.
- `c: float` – Wie weit die Platte neben dem Blech noch drückt.
- `b_c: float` – Wie breit der gedrückte Streifen ist.
- `r_c: float` – Von der Mitte der Platte bis zum äusseren Ende des Drucks.
- `f_cd: float`

### Plattenkraefte

```python
class Plattenkraefte(NamedTuple)
```

Was eine Kombination in der Platte und an ihrem Blech bewirkt.

- `N: float`
- `V: float` – Ohne Vorzeichen; wohin es zeigt, sagt [[opencivil.verbindungen.ankerplatte#Plattenkraefte|nach_unten]].
- `M: float` – Aus der Ausmitte von V.
- `nach_unten: bool`
- `T: float` – Der Zug der stärker gezogenen Reihe.
- `T_2: float` – Der Zug der anderen Reihe – null, wo dort die Platte drückt.
- `C: float`
- `y: float` – Wie hoch der gedrückte Streifen ist.
- `y_max: float` – Wie hoch er höchstens sein darf.
- `schrauben: Tuple[Schnittkraefte, ...] = ()`

#### Plattenkraefte.geht_auf

```python
@property
def geht_auf(self) -> bool
```

Ob der Druck Platz hat.

#### Plattenkraefte.naht

```python
@property
def naht(self) -> Schnittkraefte
```

#### Plattenkraefte.schnitte

```python
@property
def schnitte(self) -> Tuple[Schnittkraefte, ...]
```

#### Plattenkraefte.zug

```python
@property
def zug(self) -> float
```

Der Zug aller Bolzen zusammen.

#### Plattenkraefte.e_N

```python
@property
def e_N(self) -> float
```

Wie weit neben der Mitte beider Reihen ihr Zug wirkt.

### _druckhoehe

```python
def _druckhoehe(b: Ankerplatte, R: float) -> Optional[float]
```

Aus F · y · (D − y/2) = R, mit D vom Zug bis zum äusseren Ende des Drucks – `None`: es geht nicht auf.

### gleichgewicht

```python
def gleichgewicht(b: Ankerplatte, V: float, N: float, e: float) -> Plattenkraefte
```

Wie sich eine Kombination verteilt – `N` als Zug positiv.


## Braucht

- [[opencivil.verbindungen.bausteine]]
- [[opencivil.verbindungen.gruppe]]
- [[opencivil.verbindungen.mittel.kopfbolzen]]

## Gebraucht von

- [[opencivil.verbindungen.arten.ankerplatte]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.nachweise_ankerplatte]]
