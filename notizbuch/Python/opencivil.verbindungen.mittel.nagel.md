---
erzeugt: 5b0010ac1002
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/mittel/nagel.py
> Rillennägel im Holz, durch ein Blech geschlagen.
> Paket [[opencivil.verbindungen.mittel]] · [Quelltext](../../opencivil/verbindungen/mittel/nagel.py)

## VERANTWORTUNG

Durchmesser, Abstände und Widerstand eines Rillennagels rechtwinklig zu seiner
Achse, nach SIA 265:2012, 6.4: ohne Vorbohrung (Tabellen 22 bis 25) und mit
(Tabellen 27 bis 29). [[opencivil.verbindungen.mittel.nagel#Nageltrag|Nageltrag]] rechnet, [[opencivil.verbindungen.mittel.nagel#nageltrag_schreiben|nageltrag_schreiben]]
schreibt dasselbe in die Herleitung.


## EINE STELLE, ZWEI NÄGEL

Ein Holz zwischen zwei Blechen hat an jeder Stelle des Bilds von beiden Seiten
je einen Nagel, der einmal abschert. Sie zählen zusammen, und jedes Blech
bekommt die Hälfte. Das geht nur, wo sich die Nägel nicht nahe kommen: von der
Spitze bis zur anderen Seite mehr als fünf Durchmesser (6.4.2.1.3).


## DIE EINSCHLAGTIEFE

Voll trägt ein Nagel ab 9 Durchmessern, bis 6 hinunter im Verhältnis weniger,
darunter nichts. Längs der Faser steigt der Widerstand bis 12 Durchmesser
weiter, wenn das Blech dick genug ist (Fussnote 3 der Tabellen).


## DAS LOCH IM HOLZ

Bis 5 mm und ohne Vorbohrung schwächt ein Nagel den Querschnitt nicht
(6.1.1.8), sonst zählt er wie ein Loch von seinem Durchmesser.


## EINHEITEN

Die Formeln der Norm sind an mm und N gebunden, die Rohdichte an kg/m³:
[[opencivil.verbindungen.mittel.nagel#Nageltrag|Nageltrag]] rechnet in ihnen und gibt N zurück.

## Inhalt

### Nagelgroesse

```python
class Nagelgroesse(Wahl)
```

Der Durchmesser eines Rillennagels für Bleche.

- `D4 = ('4', '⌀4')`
- `D6 = ('6', '⌀6')`

#### Nagelgroesse.d

```python
@property
def d(self) -> float
```

In mm.

### Bohrung

```python
class Bohrung(Wahl)
```

Ob das Holz vorgebohrt ist.

- `OHNE = ('ohne', T('Ohne Vorbohrung'), T('Direkt eingeschlagen: üblich, bis ρ…`
- `MIT = ('mit', T('Vorgebohrt'), T('In schwererem Holz nötig: die Abstände dü…`

#### Bohrung.vorgebohrt

```python
@property
def vorgebohrt(self) -> bool
```

#### Bohrung.widerstand

```python
@property
def widerstand(self) -> str
```

Wo der Widerstand eines Nagels steht.

#### Bohrung.abstandstabelle

```python
@property
def abstandstabelle(self) -> str
```

### mindestabstaende

```python
def mindestabstaende(d: float, bohrung: Bohrung, *, ende: bool=True, rand: bool=True, dicke: float=0.0) -> Holzabstaende
```

Die Mindestabstände in mm, für `d` und die `dicke` des Holzes in mm –
`ende` und `rand`: ob eine Kraft das Hirnholz und den Rand beansprucht.

### regelabstaende

```python
def regelabstaende(d: float, bohrung: Bohrung) -> Holzabstaende
```

Womit gerechnet wird, wo niemand eigene Abstände wählt, in mm: die
Mindestabstände, untereinander auf das übliche Lochraster und zum Rand auf
5 mm aufgerundet (nach Vorgabe, nicht nachgeschlagen).

### Nagel

```python
@dataclass(frozen=True)
class Nagel
```

Ein Rillennagel, wie er gewählt ist, in m.

- `groesse: Nagelgroesse`
- `l: float`
- `d_0: float` – Das Loch im Blech.
- `bohrung: Bohrung`

#### Nagel.name

```python
@property
def name(self) -> str
```

#### Nagel.d

```python
@property
def d(self) -> float
```

#### Nagel.f_uk

```python
@property
def f_uk(self) -> float
```

#### Nagel.d_holz

```python
@property
def d_holz(self) -> float
```

Um wie viel er das Holz schwächt.

### Beiwerte

```python
class Beiwerte(NamedTuple)
```

Was eine Zeile der Tabellen 22 und 27 vor d^1.7 stellt.

- `laengs: float`
- `quer: float`
- `mehr: float` – Längs der Faser bei 12 Durchmessern Einschlagtiefe.

### Nagellagen

```python
@dataclass(frozen=True)
class Nagellagen
```

Ein Holz der Dicke `dicke` zwischen zwei Blechen, von jeder Seite genagelt, m.

- `dicke: float`
- `blech: float`
- `bleche: ClassVar[int] = 2`
- `fugen: ClassVar[int] = 2` – Je Stelle: jeder der beiden Nägel schert einmal ab.

#### Nagellagen.trag

```python
@property
def trag(self) -> 'type[Nageltrag]'
```

### Nageltrag

```python
@dataclass(frozen=True)
class Nageltrag
```

Was die beiden Nägel einer Stelle zusammen tragen, für η_w = η_t = 1, in mm und N.

- `stift: Nagel`
- `lagen: Nagellagen`
- `waende: Tuple[Lochwand, ...]`
- `ohne_formel: ClassVar[bool] = False`

#### Nageltrag.d

```python
@property
def d(self) -> float
```

#### Nageltrag.s

```python
@property
def s(self) -> float
```

Wie tief ein Nagel im Holz steckt.

#### Nageltrag.tief

```python
@property
def tief(self) -> float
```

Dasselbe in Durchmessern.

#### Nageltrag.mehr

```python
@property
def mehr(self) -> bool
```

Ob der Widerstand längs der Faser über 9 Durchmesser hinaus steigt.

#### Nageltrag.beiwert_laengs

```python
@property
def beiwert_laengs(self) -> float
```

#### Nageltrag.grundwert

```python
@property
def grundwert(self) -> float
```

Was die Beiwerte zu Kräften macht: d^1.7, mit Vorbohrung mal √ρ_k.

#### Nageltrag.R_0

```python
@property
def R_0(self) -> float
```

#### Nageltrag.R_90

```python
@property
def R_90(self) -> float
```

#### Nageltrag.R_alpha

```python
@property
def R_alpha(self) -> float
```

Schräg zur Faser geradlinig dazwischen (Fussnote 2).

#### Nageltrag.k_tief

```python
@property
def k_tief(self) -> float
```

Was bei kleiner Einschlagtiefe bleibt.

#### Nageltrag.k_red

```python
@property
def k_red(self) -> float
```

#### Nageltrag.duktil

```python
@property
def duktil(self) -> bool
```

Ob er tief genug steckt.

#### Nageltrag.R

```python
@property
def R(self) -> float
```

Der Widerstand beider Nägel einer Stelle, N.

### nageltrag_schreiben

```python
def nageltrag_schreiben(p: Protokoll, w: Zwischenwerte, n: Nageltrag, *, d: Wert, l: Wert, t: Wert, werte: Wandwerte, eta: Wert) -> Wert
```

Der Widerstand der Nägel einer Stelle mit seiner Herleitung, mit dem Beiwert `eta` des Holzes.

### verschiebungsmodul

```python
def verschiebungsmodul(d: float) -> float
```

K_ser längs der Faser je Nagel und Fuge, Stahl–Holz ohne Vorbohrung, N/mm (Tabelle 25); `d` in mm.

### lochleibung

```python
def lochleibung(d: float, rho_k: float, bohrung: Bohrung) -> float
```

f_h,k längs der Faser, N/mm² (Tabelle 18), `d` in mm.


## Konstanten

- `REFERENZ_NAGEL = 'SIA 265:2012, 6.4.1.1'`
- `REFERENZ_VERBINDUNG = 'SIA 265:2012, 6.4.1.2, (98)'`
- `REFERENZ_VORBOHREN = 'SIA 265:2012, 6.4.1.3'`
- `REFERENZ_UEBERGRIFF = 'SIA 265:2012, 6.4.2.1.3'`
- `TABELLE_25 = 'SIA 265:2012, 6.4.2.1.5, Tabelle 25'`
- `F_UK = 600.0` – Zugfestigkeit eines Nagels, mindestens, N/mm² (6.4.1.1).
- `ROHDICHTE_BIS = 420.0` – Schwereres Holz ist vorzubohren, kg/m³ (6.4.1.3).
- `BLECH_AB = (0.5, 2.0)` – So dick muss das Blech sein, damit es über 9 Durchmesser steigt: in Durchmessern und mm.
- `UEBERGRIFF = 5.0` – Von der Spitze bis zur anderen Seite des Holzes, mehr als, in Durchmessern.
- `ABSTAND_BIS = (40.0, 20.0)` – Die grössten Abstände längs und quer zur Faser, in Durchmessern (6.4.2.1.3).
- `OHNE_SCHWAECHUNG_BIS = 5.0` – Bis zu diesem Durchmesser schwächt ein Nagel ohne Vorbohrung das Holz nicht, mm (6.1.1.8).
- `RAND_KLEIN_AB = 14.0` – Ab dieser Holzdicke darf ein Rand, den nichts beansprucht, 5 statt 10 Durchmesser haben, in Durchmessern (Tabelle 24, Fussnote 1).
- `RASTER = 20.0` – Das übliche Lochraster eines Lochblechs, mm (nach Vorgabe, nicht nachgeschlagen).
- `STAHL_HOLZ = {Bohrung.OHNE: Beiwerte(132.0, 109.0, 161.0), Bohrung.MIT: Beiwerte(6…` – Ein Rillennagel, der ein Blech am Holz hält: ohne Vorbohrung, und mit – dort noch mal √ρ_k.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.core.wert]]
- [[opencivil.verbindungen.mittel.stabduebel]]

## Gebraucht von

- [[opencivil.projekt.verbindung_holz]]
- [[opencivil.verbindungen.arten.lochblech]]
- [[opencivil.verbindungen.nachweise_nagel]]
- [[opencivil.web.verbindungsdaten]]

## Formeln aus diesem Modul

- [[Beiwert der Einschlagtiefe]] · `nageltrag_schreiben`
- [[Einschlagtiefe eines Nagels]] · `nageltrag_schreiben`
- [[Widerstand eines Nagels längs der Faser]] · `nageltrag_schreiben`
- [[Widerstand eines Nagels quer zur Faser]] · `nageltrag_schreiben`
- [[Widerstand eines Nagels schräg zur Faser]] · `nageltrag_schreiben`
- [[Widerstand eines vorgebohrten Nagels längs der Faser]] · `nageltrag_schreiben`
- [[Widerstand eines vorgebohrten Nagels quer zur Faser]] · `nageltrag_schreiben`
- [[Widerstand zweier Nägel an einer Stelle]] · `nageltrag_schreiben`
