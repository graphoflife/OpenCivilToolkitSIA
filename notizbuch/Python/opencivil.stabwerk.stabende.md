---
erzeugt: 1873f96d5fbd
art: modul
tags: [modul]
---
> [!abstract] opencivil/stabwerk/stabende.py
> die Kräfte an den Enden eines Stabs, für eine Verbindung.
> Paket [[opencivil.stabwerk]] · [Quelltext](../../opencivil/stabwerk/stabende.py)

## VERANTWORTUNG

Aus dem Befund eines ebenen oder räumlichen Balkensystems je Kombination die
Schnittgrössen an gewählten Stabenden ([[opencivil.stabwerk.stabende#endkraefte|endkraefte]]), so wie eine
Verbindung sie nimmt, die äussersten darunter ([[opencivil.stabwerk.stabende#aeusserste|aeusserste]]) und ihre
Herleitung ([[opencivil.stabwerk.stabende#Stabendenherleitung|Stabendenherleitung]]).


## VORZEICHEN

Eine Verbindung schaut vom Gelenk in ihr Bauteil hinein, und ihr Moment
wächst dorthin mit `V` ([[opencivil.verbindungen]]). Am Anfang des Stabs
ist das seine eigene Richtung, denn dort ist `V = dM/dx`
([[opencivil.stabwerk.verlauf|verlauf]]). Am Ende schaut sie ihm entgegen: beide
Querkräfte kehren sich um, `N`, `T` und die Momente bleiben. So drückt
eine Last nach unten an beiden Enden eines Trägers mit positivem V auf.


## WAS NULL IST

Ein Gelenk gibt sein Moment nur bis auf die Rundung null. Was darunter liegt
([[opencivil.stabwerk.stabende#Konstanten|RAUSCHEN]]), gilt als null – sonst wiese eine Verbindung ohne Moment
eines von 1e-12 kNm ab. Aus demselben Grund ist jeder Wert auf
[[opencivil.stabwerk.stabende#Konstanten|STELLEN]] gerundet: zwei Enden, die gleich viel bekommen, haben dann
wirklich denselben Wert, und massgebend ist auf jedem Rechner dasselbe.


## EINHEITEN

SI-Basis: N, Nm, m.

## Inhalt

### Stabende

```python
@dataclass(frozen=True)
class Stabende
```

Ein Ende eines Stabs: sein Anfang oder sein Ende.

- `stab: str`
- `am_ende: bool`
- `quer: str = 'V_z'` – Welche Querkraft des Stabs die Verbindung als ihr V nimmt: `V_z` oder `V_y`.

#### Stabende.name

```python
@property
def name(self) -> str
```

Wie es in Meldungen und im Namen einer Kombination heisst: «L2 am Anfang».

### Endkraefte

```python
@dataclass(frozen=True)
class Endkraefte
```

Was in einer Kombination an einem Stabende wirkt, vom Gelenk in den Stab geschaut.

- `kombination: str`
- `ende: Stabende`
- `werte: Dict[str, float]` – Je Schnittgrösse ([[opencivil.stabwerk.verlauf#Konstanten|SCHNITTGROESSEN]]) ihr Wert in N oder Nm.

#### Endkraefte.name

```python
@property
def name(self) -> str
```

Wie sie als Kombination der Verbindung heisst: «GZT, L2 am Anfang».

#### Endkraefte.V

```python
@property
def V(self) -> float
```

#### Endkraefte.N

```python
@property
def N(self) -> float
```

#### Endkraefte.M

```python
@property
def M(self) -> float
```

#### Endkraefte.uebrig

```python
def uebrig(self, nimmt: Sequence[str]) -> List[str]
```

Welche Schnittgrössen wirken, die eine Verbindung nicht nimmt – `nimmt` aus V, N und M.

### endkraefte

```python
def endkraefte(kombinationen: Sequence[Tuple[str, Mapping[str, Stabverlauf]]], enden: Sequence[Stabende]) -> List[Endkraefte]
```

Je Kombination – `(Name, je Stab sein Verlauf)` – die Kräfte an jedem
der `enden`. Ein Stab, den eine Kombination nicht kennt, zählt dort nicht.

### _am

```python
def _am(verlauf: Stabverlauf, am_ende: bool) -> Dict[str, float]
```

Die Schnittgrössen gleich neben dem Knoten, auf der Seite des Stabs.

### aeusserste

```python
def aeusserste(kraefte: Sequence[Tuple[str, Endkraefte]]) -> List[Tuple[str, Endkraefte]]
```

Von den Kräften, je mit ihrem Namen, die mit dem grössten und dem
kleinsten N und den grössten Beträgen von V und M, in derselben Folge.
Was überall null ist, zählt nicht; ist alles null, bleibt die erste. Bei
gleichen Werten zählt die erste.

### Stabendenherleitung

```python
class Stabendenherleitung(Prozedur)
```

Woher die Kombinationen einer Verbindung aus einem Balkensystem kommen:
das System, die Stabenden, die Regel und die äussersten Werte. Sie rechnet
nichts: die Kräfte stehen fest, bevor die Verbindung gebaut wird.

- `THEMA = T('Kräfte vom Stabende')`

#### Stabendenherleitung.rechne

```python
def rechne(self, e: Eingaben, p: Protokoll) -> Ausfuehrung
```

#### Stabendenherleitung.ohne_kombination

```python
def ohne_kombination(self) -> str
```

Der Satz, wenn nichts kommt.

#### Stabendenherleitung.woher

```python
def woher(self, p: Protokoll) -> None
```

Aus welchem System, und was daraus genommen ist.

#### Stabendenherleitung.annahmen

```python
def annahmen(self, p: Protokoll) -> None
```

Was dabei gilt.

#### Stabendenherleitung._tabelle

```python
def _tabelle(self, p: Protokoll) -> None
```

Die äussersten – und wie viele darüber hinaus gerechnet sind.


## Konstanten

- `AM_ENDE_GEKEHRT = ('V_y', 'V_z')` – Was sich umkehrt, wenn man vom Ende her in den Stab schaut.
- `MOMENT_ZU = {'V_z': 'M_y', 'V_y': 'M_z'}` – Je Querkraft das Moment, das mit ihr waechst.
- `RAUSCHEN = 1e-09` – Bis zu welchem Teil der grössten Schnittgrösse des Stabs ein Wert am Ende Rundung ist.
- `STELLEN = 3` – Auf so viele Stellen nach dem Komma von N und Nm ist ein Wert gerundet.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.stabwerk.stellen]]
- [[opencivil.stabwerk.verlauf]]

## Gebraucht von

- [[opencivil.projekt.aufbau.von_stabenden]]
- [[opencivil.verbindungen.fusskraefte]]
