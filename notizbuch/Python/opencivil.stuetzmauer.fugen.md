---
erzeugt: 71d3afbb9e17
art: modul
tags: [modul]
---
> [!abstract] opencivil/stuetzmauer/fugen.py
> die Fugen in einer Schwergewichtsmauer.
> Paket [[opencivil.stuetzmauer]] · [Quelltext](../../opencivil/stuetzmauer/fugen.py)

## VERANTWORTUNG

Wo eine Schwergewichtsmauer waagrecht geschnitten wird, was dort wirkt und
was der unbewehrte Beton widersteht, in Zahlen – die Herleitung schreiben
die Nachweise ([[opencivil.stuetzmauer.unbewehrt|.unbewehrt]]).


## WAS WIRKT (nach Vorgabe, dem Benutzer am 2026-12-22 vorgeschlagen)

Der Teil der Mauer über einer Fuge ist selbst eine Schwergewichtsmauer, die
Fuge ihre Sohle: dieselbe Rechnung ([[opencivil.stuetzmauer.kraefte|.kraefte]]) gibt, was in ihr wirkt.
Geschnitten wird in [[opencivil.stuetzmauer.fugen#Konstanten|STELLEN]] Fugen gleichen Abstands, die unterste
an der Sohle. Es gilt der Erddruck für Beton und Gebrauch, in der Regel der
erhöhte aktive; das Wasser drückt auch in die Fuge, zwischen den Spiegeln
hinten und vorn geradlinig verteilt. Der Erdwiderstand vor dem Fuss zählt
nicht. Die Fälle der Tragsicherheit wie in der Fussplatte einer
Winkelstützmauer ([[opencivil.stuetzmauer.kraefte#betonfaelle|betonfaelle]]).


## WAS WIDERSTEHT

- Druck: der Beton zieht nicht, und seine Druckfestigkeit zählt um 20 %
  abgemindert (SIA 262:2025, 5.5.1.2, 5.5.1.3). Im Gleichgewicht steht die
  Resultierende mitten im Spannungsblock, N = f · (d − 2·e): das begrenzt
  die Ausmitte.
- Klaffen im Gebrauch: höchstens bis zur Mitte der Fuge, \|e\| ≤ d/3 – nach
  Vorgabe, nicht nachgeschlagen: 5.5.1 nennt keine Grenze.
- Abscheren: die Schubfestigkeit einer Fuge (Gl. (54), Tabelle 11) auf der
  gedrückten Breite d − 2·e. Ihre obere Grenze rechnet mit k_c = 0.5
  (4.3.4.3.1): das ist die sichere Seite.


## EINHEITEN

Die Fugen in m und kN wie [[opencivil.stuetzmauer.kraefte|.kraefte]], die Widerstände in SI, je Meter.

## Inhalt

### Fugenflaeche

```python
class Fugenflaeche(Wahl)
```

Wie rau eine Betonierfuge ist (SIA 262:2025, Tabelle 11).

- `SEHR_GLATT = ('sehr_glatt', T('sehr glatt'), T('Gegen eine Schalung aus Stahl, Kun…`
- `GLATT = ('glatt', T('glatt', zusammenhang='fuge'), T('Der Beton ist nicht nac…`
- `RAU = ('rau', T('rau', zusammenhang='fuge'), T('Die Oberfläche ist stark au…`
- `FORMSCHLUESSIG = ('formschluessig', T('verzahnt'), T('Schubnocken, mindestens 10 mm ti…`

#### Fugenflaeche.beiwerte

```python
@property
def beiwerte(self) -> Tuple[float, float]
```

k_cτ und k_cσ.

### Fuge

```python
@dataclass(frozen=True)
class Fuge
```

Eine Fuge: die Mauer über ihr, mit ihren Fällen.

- `mauer: Mauer`
- `faelle: Tuple[Betonfall, ...]`
- `kern: Sohle` – Der Gebrauch, mit der grössten Ausmitte.

#### Fuge.z

```python
@property
def z(self) -> float
```

Die Tiefe unter der Oberkante der Mauer, in m.

#### Fuge.d

```python
@property
def d(self) -> float
```

Die Dicke der Mauer in der Fuge, in m.

### fugen

```python
def fugen(m: Mauer) -> List[Fuge]
```

Die Fugen einer Schwergewichtsmauer, von oben nach unten.

### Stelle

```python
@dataclass(frozen=True)
class Stelle
```

Eine Fuge in einem Fall, mit dem Grad ihres Nachweises – null, wo es kein Gleichgewicht gibt.

- `fuge: Fuge`
- `sohle: Sohle`
- `fall: Optional[Betonfall]` – Der Fall der Tragsicherheit – `None` im Gebrauch.
- `widerstand: float` – Die grösste Ausmitte in m oder die Schubkraft in N/m, die aufzunehmen ist.
- `grad: float`

### druck

```python
def druck(alle: Sequence[Fuge], f_cd: float) -> Stelle
```

Wo die Ausmitte ihrer Grenze am nächsten kommt: e_Rd = d/2 · (1 − N/(d · 0.8 · f_cd)).

### klaffen

```python
def klaffen(alle: Sequence[Fuge]) -> Stelle
```

Wo die Fuge im Gebrauch am weitesten klafft.

### schubfestigkeit

```python
def schubfestigkeit(flaeche: Fugenflaeche, sigma: float, *, tau_cd: float, f_cd: float) -> float
```

Die Schubfestigkeit einer Fuge unter dem Druck `sigma` ≥ 0, in Pa (Gl. (54)).

### abscheren

```python
def abscheren(alle: Sequence[Fuge], flaeche: Fugenflaeche, *, tau_cd: float, f_cd: float) -> Stelle
```

Wo der Schub seinem Widerstand am nächsten kommt, auf der gedrückten Breite d − 2·\|e\|.


## Konstanten

- `REFERENZ_FUGE = 'SIA 262:2025, 4.3.4.3.2, (54), Tabelle 11'`
- `STELLEN = 10` – In so vielen Fugen gleichen Abstands ist die Mauer geschnitten, die unterste an der Sohle.
- `ABMINDERUNG = 0.8` – Um so viel zählt die Druckfestigkeit des unbewehrten Betons weniger (SIA 262:2025, 5.5.1.2).
- `KLAFFGRENZE = 1.0 / 3.0` – Die Grenze der Ausmitte im Gebrauch, bezogen auf d: die Fuge klafft bis zur Mitte.
- `SCHUBGRENZE = 0.3` – Die obere Grenze der Schubfestigkeit einer Fuge, bezogen auf k_c · f_cd (SIA 262:2025, (54)).
- `K_C = 0.5` – Womit f_cd in einer Fuge zählt (SIA 262:2025, 4.3.4.3.1).

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.erddruck.wand]]
- [[opencivil.stuetzmauer.kraefte]]

## Gebraucht von

- [[opencivil.projekt.stuetzmauer]]
- [[opencivil.stuetzmauer.bauteil]]
- [[opencivil.stuetzmauer.herleitung]]
- [[opencivil.stuetzmauer.hilfe]]
- [[opencivil.stuetzmauer.kraefte]]
- [[opencivil.stuetzmauer.unbewehrt]]
- [[opencivil.verbindungen.arten.fuge]]
- [[opencivil.verbindungen.fuge]]
- [[opencivil.verbindungen.nachweise_fuge]]
- [[opencivil.web.stuetzmauerdaten]]
