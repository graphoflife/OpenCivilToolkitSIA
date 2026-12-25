---
erzeugt: 711294e7d881
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/mittel/nagel.py
> Nägel im Holz, durch ein Blech oder eine Lasche geschlagen.
> Paket [[opencivil.verbindungen.mittel]] · [Quelltext](../../opencivil/verbindungen/mittel/nagel.py)

## VERANTWORTUNG

Durchmesser, Abstände und Widerstand eines Nagels rechtwinklig zu seiner
Achse, nach SIA 265:2012, 6.4: ohne Vorbohrung (Tabellen 22 bis 25) und mit
(Tabellen 27 bis 29). [[opencivil.verbindungen.mittel.nagel#Nageltrag|Nageltrag]] rechnet, [[opencivil.verbindungen.mittel.nagel#nageltrag_schreiben|nageltrag_schreiben]]
schreibt dasselbe in die Herleitung.


## EINE STELLE, ZWEI NÄGEL

Ein Holz zwischen zwei Blechen oder Laschen hat an jeder Stelle des Bilds von
beiden Seiten je einen Nagel, der einmal abschert. Sie zählen zusammen, und jedes
Blech bekommt die Hälfte. Das geht nur, wo sich die Nägel nicht nahe kommen: von der
Spitze bis zur anderen Seite mehr als fünf Durchmesser (6.4.2.1.3).


## DIE EINSCHLAGTIEFE

Voll trägt ein Nagel ab 9 Durchmessern, bis 6 hinunter im Verhältnis weniger,
darunter nichts. Längs der Faser steigt der Widerstand bis 12 Durchmesser
weiter, wenn das Blech dick genug ist (Fussnote 3 der Tabellen). Auch eine Lasche
trägt erst ab 9 Durchmessern Dicke voll (Tabellen 23 und 28); sind Tiefe und
Dicke zu klein, zählt das kleinere Verhältnis.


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

### Drahtgroesse

```python
class Drahtgroesse(Wahl)
```

Der Durchmesser eines Nagels von Holz zu Holz – die üblichen (nach Vorgabe, nicht nachgeschlagen).

- `D28 = ('2.8', '⌀2.8')`
- `D31 = ('3.1', '⌀3.1')`
- `D35 = ('3.5', '⌀3.5')`
- `D40 = ('4', '⌀4')`
- `D45 = ('4.5', '⌀4.5')`
- `D50 = ('5', '⌀5')`
- `D55 = ('5.5', '⌀5.5')`
- `D60 = ('6', '⌀6')`

#### Drahtgroesse.d

```python
@property
def d(self) -> float
```

In mm.

### Nagelart

```python
class Nagelart(Wahl)
```

Wie der Schaft eines Nagels ist.

- `GLATT = ('glatt', T('Glatt'), T('Der gewöhnliche Nagel'))`
- `RILLEN = ('rillen', T('Mit Rillen'), T('Hält besser: trägt längs der Faser etw…`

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

#### Bohrung.dickentabelle

```python
@property
def dickentabelle(self) -> str
```

#### Bohrung.mindestdicke

```python
def mindestdicke(self, d: float) -> float
```

Wie dick jedes der Hölzer mindestens ist, in mm.

### mindestabstaende

```python
def mindestabstaende(d: float, bohrung: Bohrung, *, ende: bool=True, rand: bool=True, dicke: float=0.0) -> Holzabstaende
```

Die Mindestabstände in mm, für `d` und die `dicke` des Holzes in mm –
`ende` und `rand`: ob eine Kraft das Hirnholz und den Rand beansprucht.

### regelabstaende

```python
def regelabstaende(d: float, bohrung: Bohrung, raster: float=RASTER) -> Holzabstaende
```

Womit gerechnet wird, wo niemand eigene Abstände wählt, in mm: die
Mindestabstände, untereinander auf das Lochraster und zum Rand auf 5 mm
aufgerundet (nach Vorgabe, nicht nachgeschlagen).

### Nagel

```python
@dataclass(frozen=True)
class Nagel
```

Ein Nagel, wie er gewählt ist, in m.

- `groesse: 'Nagelgroesse | Drahtgroesse'`
- `l: float`
- `d_0: float` – Das Loch im Blech – ohne Blech sein eigener Durchmesser.
- `bohrung: Bohrung`
- `art: Nagelart = Nagelart.RILLEN`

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
- `mehr: float = math.nan` – Längs der Faser bei 12 Durchmessern Einschlagtiefe – nur mit einem Blech.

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

#### Nagellagen.davor

```python
@property
def davor(self) -> float
```

Was ein Nagel durchquert, bis er im Holz steckt.

### Nagellaschen

```python
@dataclass(frozen=True)
class Nagellaschen
```

Ein Holz der Dicke `t_2` zwischen zwei Laschen aus Holz von `t_1`, von jeder Seite genagelt, m.

- `t_1: float`
- `t_2: float`
- `bleche: ClassVar[int] = 0`
- `fugen: ClassVar[int] = 2`

#### Nagellaschen.trag

```python
@property
def trag(self) -> 'type[Nageltrag]'
```

#### Nagellaschen.davor

```python
@property
def davor(self) -> float
```

### Nageltrag

```python
@dataclass(frozen=True)
class Nageltrag
```

Was die beiden Nägel einer Stelle zusammen tragen, für η_w = η_t = 1, in mm und N.

- `stift: Nagel`
- `lagen: 'Nagellagen | Nagellaschen'`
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

#### Nageltrag.beiwerte

```python
@property
def beiwerte(self) -> Beiwerte
```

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

#### Nageltrag.leichter

```python
@property
def leichter(self) -> int
```

Welches der Hölzer die kleinere Rohdichte hat: sie zählt.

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

Ob er voll trägt.

#### Nageltrag.R

```python
@property
def R(self) -> float
```

Der Widerstand beider Nägel einer Stelle, N.

### Laschennageltrag

```python
@dataclass(frozen=True)
class Laschennageltrag(Nageltrag)
```

Dasselbe durch zwei Laschen aus Holz – `waende`: die Lasche und das Holz dazwischen.

#### Laschennageltrag.beiwerte

```python
@property
def beiwerte(self) -> Beiwerte
```

#### Laschennageltrag.mehr

```python
@property
def mehr(self) -> bool
```

#### Laschennageltrag.k_dicke

```python
@property
def k_dicke(self) -> float
```

Was bei einer dünnen Lasche bleibt.

#### Laschennageltrag.k_tief

```python
@property
def k_tief(self) -> float
```

### nageltrag_schreiben

```python
def nageltrag_schreiben(p: Protokoll, w: Zwischenwerte, n: Nageltrag, *, d: Wert, l: Wert, t: Wert, waende: Sequence[Wandwerte], eta: Wert) -> Wert
```

Der Widerstand der Nägel einer Stelle mit seiner Herleitung, mit dem Beiwert
`eta` des Holzes; `t` ist, was ein Nagel vorher durchquert.

### verschiebungsmodul

```python
def verschiebungsmodul(d: float, blech: bool=True) -> float
```

K_ser längs der Faser je Nagel und Fuge, ohne Vorbohrung, N/mm; `d` in mm.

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
- `REFERENZ_SCHLUPF = 'SIA 265:2012, 6.4.2.1.4'`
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
- `HOLZ_HOLZ = {(Nagelart.GLATT, Bohrung.OHNE): Beiwerte(92.0, 92.0), (Nagelart.RILL…` – Dasselbe von Holz zu Holz.
- `VERSCHIEBUNG = {True: 120.0, False: 60.0}` – Der Beiwert des Verschiebungsmoduls ohne Vorbohrung, je ob ein Blech dabei ist (Tabelle 25).

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.core.wert]]
- [[opencivil.verbindungen.mittel.stabduebel]]

## Gebraucht von

- [[opencivil.projekt.verbindung_holz]]
- [[opencivil.verbindungen.arten.genagelt]]
- [[opencivil.verbindungen.arten.lochblech]]
- [[opencivil.verbindungen.arten.nagelstoss]]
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
