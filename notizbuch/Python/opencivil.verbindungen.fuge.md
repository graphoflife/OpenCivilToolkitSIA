---
erzeugt: 2cf28dbb9246
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/fuge.py
> woraus eine Fuge zwischen zwei Betonen für ihre Nachweise besteht.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/fuge.py)

## VERANTWORTUNG

Ein Streifen einer Fuge mit den Stäben, die quer durch sie gehen
([[opencivil.verbindungen.fuge#Fuge|Fuge]]), und was N und M in ihm bewirken ([[opencivil.verbindungen.fuge#gleichgewicht|gleichgewicht]]).


## DAS MODELL (nach Vorgabe, nicht nachgeschlagen)

Der Beton drückt in einem Block am Rand, mit f = 0.5 · f_cd, und zieht nie;
auf der anderen Seite zieht eine Lage der Stäbe, mit höchstens 0.8 · f_yd: die
Abminderungen für Fugen in zusammengesetzten Bauteilen (SIA 262:2025,
4.3.4.3.1). Hält der Druck das Moment allein, ziehen die Stäbe nichts; zieht N
so stark, dass nichts mehr drückt, ziehen beide Lagen. Gedrückte Stäbe zählen
nicht.


## EINHEITEN

SI-Basis, für den ganzen Streifen.

## Inhalt

### Stablage

```python
class Stablage(Wahl)
```

Wo die Stäbe in der Dicke stehen.

- `BEIDSEITS = ('beidseits', beschriftung(T('An beiden Seiten')), T('Zwei Lagen, je …`
- `MITTE = ('mitte', beschriftung(T('In der Mitte')), T('Eine Lage in der Mitte …`

### Stabende

```python
class Stabende(Wahl)
```

Wie die Stäbe unter der Fuge enden.

- `HAKEN = ('haken', beschriftung(T('Mit Haken')), T('Am Ende abgebogen: das spa…`
- `GERADE = ('gerade', beschriftung(T('Gerade')), T('Ohne Haken: die ganze Länge …`

### Staebe

```python
@dataclass(frozen=True)
class Staebe
```

Die Stäbe quer durch die Fuge, Masse in m.

- `D: float`
- `s: float` – Der Abstand von Stab zu Stab in einer Lage.
- `lage: Stablage`
- `c: float` – Die Überdeckung zur Seite; in der Mitte bis zum Rand.
- `l_u: float` – Wie weit sie unter der Fuge reichen.
- `l_o: float` – Wie weit sie über der Fuge reichen.
- `ende: Stabende`

#### Staebe.lagen

```python
@property
def lagen(self) -> int
```

### Fuge

```python
@dataclass(frozen=True)
class Fuge
```

Die Bausteine eines Streifens, für alle Kombinationen dieselben.

- `b: float`
- `d: float`
- `flaeche: Fugenflaeche`
- `f_c: float` – Was der Beton in der Fuge drückt, k_c · f_cd des schwächeren.
- `staebe: Optional[Staebe]`
- `f_s: float` – Was die Stäbe ziehen, k_f · f_yd – null ohne Stäbe.
- `gestossen: bool` – Ob die Stäbe über der Fuge mit anderen übergreifen, statt für sich verankert zu sein.
- `plastisch: bool` – Ob der Stoss mehr halten muss, weil der Stahl dort fliessen könnte.

#### Fuge.A_1

```python
@property
def A_1(self) -> float
```

Die Stäbe einer Lage.

#### Fuge.A_s

```python
@property
def A_s(self) -> float
```

#### Fuge.z_s

```python
@property
def z_s(self) -> float
```

Von der Mitte der Dicke zu einer Lage.

#### Fuge.d_s

```python
@property
def d_s(self) -> float
```

Vom gedrückten Rand zu den Stäben, die ziehen – ohne Stäbe die Mitte.

### Fugenwirkung

```python
class Fugenwirkung(NamedTuple)
```

Was eine Kombination im Streifen bewirkt.

- `N: float`
- `V: float`
- `M: float`
- `Z: Optional[float]` – Was die Stäbe für N und M zusammen ziehen – `None`, wo die Fuge N und M nicht trägt.
- `x: float` – Wie breit die Fuge drückt: nur dort haften die Betone aneinander.

#### Fugenwirkung.P

```python
@property
def P(self) -> float
```

Der Druck, positiv.

#### Fugenwirkung.offen

```python
@property
def offen(self) -> bool
```

Ob N so zieht, dass nirgends mehr etwas drückt.

### gleichgewicht

```python
def gleichgewicht(f: Fuge, N: float, V: float, M: float) -> Fugenwirkung
```

Wie sich N und M auf Beton und Stäbe verteilen, so breit gedrückt wie möglich – `M` nie negativ.


## Konstanten

- `K_F = 0.8` – Womit f_yd in einer Fuge zählt (SIA 262:2025, 4.3.4.3.1).
- `NICHTS = 1e-06` – Unter dieser Kraft wirkt nichts, N.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.stuetzmauer.fugen]]

## Gebraucht von

- [[opencivil.projekt.verbindung_beton]]
- [[opencivil.verbindungen.arten.betonauflager]]
- [[opencivil.verbindungen.arten.betonauflager_bild]]
- [[opencivil.verbindungen.arten.betonierfuge]]
- [[opencivil.verbindungen.arten.bewehrungsanschluss]]
- [[opencivil.verbindungen.arten.fuge]]
- [[opencivil.verbindungen.arten.fuge_bild]]
- [[opencivil.verbindungen.arten.konsole]]
- [[opencivil.verbindungen.arten.konsole_bild]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.nachweise_ausklinkung]]
- [[opencivil.verbindungen.nachweise_fuge]]
- [[opencivil.verbindungen.nachweise_stabwerk]]
- [[opencivil.verbindungen.stabwerk]]
- [[opencivil.web.verbindungsdaten]]
