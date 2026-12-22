---
erzeugt: 2e9b0f4c657a
art: modul
tags: [modul]
---
> [!abstract] opencivil/einwirkungen/schnee.py
> die Schneelast nach SIA 261:2020, Kap. 5.
> Paket [[opencivil.einwirkungen]] · [Quelltext](../../opencivil/einwirkungen/schnee.py)

## VERANTWORTUNG

Aus dem Ort ([[opencivil.einwirkungen.schnee#Schneeort|Schneeort]]) und dem Dach ([[opencivil.einwirkungen.schnee#Dach|Dach]]) die
charakteristische Schneelast: s_k auf waagrechtem Gelände, je Dachseite der
Dachformbeiwert und die Last q_k je m² Grundriss, gleichmässig (Lastmodell
1) und verweht (Lastmodell 2), dazu das Dreieck am Höhensprung zu einem
höheren Bau, der Überhang am Dachrand und die Reduktionsbeiwerte ψ
([[opencivil.einwirkungen.schnee#rechne|rechne]]). Was nicht geht, sagt der Befund als Meldung.


## QUELLE

SIA 261:2020, Kap. 5, am Seitenbild gelesen (S. 25 bis 28): Gl. (9) und (10),
C_e nach 5.2.4, μ_1 nach Figur 2 – 0.8 bis 30°, von dort geradlinig bis null
bei 60° –, die Erhöhung grosser Dächer nach 5.3.5 und Figur 4, das Dreieck
nach 5.3.6 und Figur 5, der Überhang nach 5.3.7. Die ψ aus SIA 260:2013,
Tabelle 2 (S. 33). Den Zuschlag zur Meereshöhe liest man in der Karte des
Anhangs D ab; die Karte selbst steht nicht im Werkzeug.


## WAS FEHLT

Aneinandergereihte Satteldächer (μ_2) und Tonnendächer (μ_3) der Figur 3.


## EINHEITEN

Längen und Höhen in m, Winkel in Grad, Lasten in kN/m² je Grundrissfläche,
der Überhang in kN/m.

## Inhalt

### Hoehenzuschlag

```python
class Hoehenzuschlag(Wahl)
```

Was die Karte des Anhangs D zur Meereshöhe gibt: h_0 − Meereshöhe.

- `MINUS_200 = ('-200', '−200 m')`
- `NULL = ('0', '±0 m')`
- `PLUS_200 = ('+200', '+200 m')`
- `PLUS_400 = ('+400', '+400 m')`
- `PLUS_500 = ('+500', '+500 m')`

#### Hoehenzuschlag.meter

```python
@property
def meter(self) -> float
```

### Windlage

```python
class Windlage(Wahl)
```

Wie der Wind das Dach trifft – er gibt den Expositionsbeiwert C_e (5.2.4).

- `NORMAL = ('normal', T('normal', zusammenhang='windlage'), T('Normale Windexpos…`
- `AUSGESETZT = ('ausgesetzt', T('ausgesetzt', zusammenhang='windlage'), T('Dem Wind …`
- `GESCHUETZT = ('geschuetzt', T('geschützt', zusammenhang='windlage'), T('Vor dem Wi…`

#### Windlage.C_e

```python
@property
def C_e(self) -> float
```

### Dachform

```python
class Dachform(Wahl)
```

Die Form des Dachs, im Schnitt quer zum First.

- `FLACH = ('flach', T('Flachdach'), T('Ohne Neigung'))`
- `SATTEL = ('sattel', T('Satteldach'), T('Zwei Seiten, je mit ihrer Neigung, der…`
- `PULT = ('pult', T('Pultdach'), T('Eine Seite, geneigt quer zu b'))`

### Schneefang

```python
class Schneefang(Wahl)
```

Ob der Schnee vom geneigten Dach gleiten kann (5.3.3, 5.3.4).

- `OHNE = ('ohne', T('gleitet ab'), T('Nichts hält den Schnee: μ₁ nimmt von 30°…`
- `MIT = ('mit', T('wird gehalten'), T('Schneefang, Schneestopper oder eine Br…`

### Hoehensprung

```python
class Hoehensprung(Wahl)
```

Ob das Dach an einen höheren Bau stösst (5.3.6).

- `OHNE = ('ohne', T('ohne', zusammenhang='hoehensprung'), T('Das Dach steht fü…`
- `MIT = ('mit', T('mit', zusammenhang='hoehensprung'), T('Links steht ein höh…`

### Schneeort

```python
@dataclass(frozen=True)
class Schneeort
```

Wo das Gebäude steht.

- `hoehe: float` – Meereshöhe in m.
- `zuschlag: Hoehenzuschlag = Hoehenzuschlag.NULL`
- `windlage: Windlage = Windlage.NORMAL`
- `C_T: float = 1.0`

#### Schneeort.h_0

```python
@property
def h_0(self) -> float
```

Die Bezugshöhe in m (Anhang D).

### Dach

```python
@dataclass(frozen=True)
class Dach
```

Das Dach im Grundriss b · d: b längs des Firsts, d quer dazu – so
liegt der Schnitt der Zeichnung. `alpha` je Seite von links.

- `form: Dachform`
- `b: float`
- `d: float`
- `alpha: Tuple[float, ...] = (0.0,)`
- `schneefang: Schneefang = Schneefang.OHNE`
- `delta_h: Optional[float] = None` – Wie viel höher der Bau daneben ist, in m – `None`: es steht keiner da.

#### Dach.first

```python
@property
def first(self) -> Optional[float]
```

Wo der First eines Satteldachs liegt, in m ab dem linken Rand – die Traufen gleich hoch.

#### Dach.hoch

```python
@property
def hoch(self) -> float
```

Wie hoch das Dach selbst ist, von der tiefsten Traufe bis zum höchsten Punkt, in m.

#### Dach.fast_waagrecht

```python
@property
def fast_waagrecht(self) -> bool
```

#### Dach.gross

```python
@property
def gross(self) -> bool
```

Fast waagrecht, und länger und breiter als 20 m (5.3.5).

### Dachseite

```python
@dataclass(frozen=True)
class Dachseite
```

Eine Seite des Dachs mit ihrer Last.

- `kurz: str` – `dach`, wo es nur eine gibt, sonst `links` und `rechts`.
- `name: str`
- `alpha: float`
- `mu: float`
- `q: float` – Lastmodell 1, in kN/m² Grundriss.

#### Dachseite.q_halb

```python
@property
def q_halb(self) -> float
```

Die verwehte Seite im Lastmodell 2.

### Sprung

```python
@dataclass(frozen=True)
class Sprung
```

Das Dreieck am höheren Bau, zusätzlich zur Last der Seite an der Wand.

- `q_1: float` – Lastmodell 1 der Dachseite an der Wand – so viel kommt dort dazu.
- `l_s: float` – Wie weit das Dreieck reicht, in m.
- `q_rand: float` – Was vom Dreieck am freien Rand bleibt, wo es über das Dach hinausreichte – sonst null.

#### Sprung.q_max

```python
@property
def q_max(self) -> float
```

Die Last an der Wand, mit dem Dreieck.

### Ueberhang

```python
@dataclass(frozen=True)
class Ueberhang
```

Der Schnee, der über den Dachrand hängt.

- `h_S: float` – Schneehöhe auf dem Dach, in m.
- `Q: float` – Linienlast am Rand, in kN/m.

#### Ueberhang.a

```python
@property
def a(self) -> float
```

Höhe und Breite des Überhangs, in m.

### Schneebefund

```python
@dataclass(frozen=True)
class Schneebefund
```

Was die Rechnung fand – ohne Lasten, wo eine Meldung sie anhält.

- `ort: Schneeort`
- `dach: Dach`
- `meldungen: Tuple[Meldung, ...] = ()`
- `s_k: float = 0.0`
- `psi: Tuple[float, ...] = ()`
- `seiten: Tuple[Dachseite, ...] = ()`
- `sprung: Optional[Sprung] = None`
- `ueberhang: Optional[Ueberhang] = None`

#### Schneebefund.gerechnet

```python
@property
def gerechnet(self) -> bool
```

### s_k

```python
def s_k(h_0: float) -> float
```

Die Schneelast auf waagrechtem Gelände, in kN/m² (Gl. (10)).

### psi

```python
def psi(h_0: float) -> Tuple[float, ...]
```

ψ_0, ψ_1 und ψ_2 des Schnees, nie unter null.

### mu_1

```python
def mu_1(alpha: float, dach: Dach) -> float
```

Der Dachformbeiwert einer Seite mit der Neigung `alpha`.

### seitennamen

```python
def seitennamen(form: Dachform) -> Tuple[Tuple[str, str], ...]
```

Je Seite des Dachs von links ihr Kurzname und wie sie heisst.

### pruefen

```python
def pruefen(ort: Schneeort) -> List[Meldung]
```

Warum der Ort keine Schneelast nach der Norm gibt.

### rechne

```python
def rechne(ort: Schneeort, dach: Dach) -> Schneebefund
```

Die Schneelasten auf dem Dach – oder, warum es keine gibt.

### _sprung

```python
def _sprung(dach: Dach, q: float) -> Optional[Sprung]
```

An der Wand kommt `q` noch einmal dazu, nach l_s = 2 · Δh nichts mehr (5.3.6).

### _ueberhang

```python
def _ueberhang(ort: Schneeort, q: float) -> Optional[Ueberhang]
```

Über 800 m Meereshöhe, aus der Schneehöhe der Seite mit der grössten Last `q`.


## Konstanten

- `SIA = 'SIA 261:2020'`
- `SIA_GRENZEN = f'{SIA}, 5.1.4'`
- `SIA_LAST = f'{SIA}, 5.2.2, Gl. (9)'`
- `SIA_LAGE = f'{SIA}, 5.2.4'`
- `SIA_THERMISCH = f'{SIA}, 5.2.5'`
- `SIA_GELAENDE = f'{SIA}, 5.2.6, Gl. (10)'`
- `SIA_KARTE = 'SIA 261:2020, Anhang D'`
- `SIA_DACHFORM = f'{SIA}, 5.2.3, Figur 2'`
- `SIA_LASTMODELLE = f'{SIA}, 5.3.1, Figur 3'`
- `SIA_PULT = f'{SIA}, 5.3.2'`
- `SIA_SCHNEEFANG = f'{SIA}, 5.3.4'`
- `SIA_GROSS = f'{SIA}, 5.3.5, Figur 4'`
- `SIA_SPRUNG = f'{SIA}, 5.3.6, Figur 5'`
- `SIA_UEBERHANG = f'{SIA}, 5.3.7'`
- `SIA_PSI = 'SIA 260:2013, Tabelle 2'`
- `HOECHSTE_LAGE = 2000.0` – Über dieser Meereshöhe gelten die Bestimmungen nicht, in m (5.1.4).
- `S_K_MINDESTENS = 0.9` – Die kleinste Schneelast auf dem Gelände, in kN/m² (Gl. (10)).
- `MU_FLACH = 0.8` – μ_1 des flachen Dachs, und mit Schneefang bei jeder Neigung.
- `NEIGUNG_WAAGRECHT = 10.0` – Ein Dach gilt bis zu dieser Neigung als fast waagrecht, in Grad (5.3.5).
- `MU_GROSS = 1.0`
- `UEBERHANG_AB = 800.0` – Über dieser Meereshöhe hängt Schnee über den Dachrand, in m (5.3.7).
- `RAUMLAST = 3.0` – Die Raumlast, aus der die Schneehöhe auf dem Dach folgt, in kN/m³ (5.3.7).
- `PSI_HOEHEN = (60.0, 250.0, 1000.0)` – Je Reduktionsbeiwert die Höhe in 1 − h/h_0 (SIA 260:2013, Tabelle 2), in m.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.wahl]]
- [[opencivil.stabwerk.system]]

## Gebraucht von

- [[opencivil.einwirkungen.herleitung]]
- [[opencivil.einwirkungen.hilfe]]
- [[opencivil.einwirkungen.kombinationen]]
- [[opencivil.einwirkungen.lastwahl]]
- [[opencivil.einwirkungen.werk]]
- [[opencivil.einwirkungen.wind]]
- [[opencivil.einwirkungen.windherleitung]]
- [[opencivil.projekt.schnee_wind]]
- [[opencivil.web.schneewinddaten]]
