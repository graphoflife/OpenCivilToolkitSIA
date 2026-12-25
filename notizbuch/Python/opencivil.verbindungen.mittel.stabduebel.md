---
erzeugt: dce3baa4d42d
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/mittel/stabduebel.py
> Stabdübel und Bolzen im Holz.
> Paket [[opencivil.verbindungen.mittel]] · [Quelltext](../../opencivil/verbindungen/mittel/stabduebel.py)

## VERANTWORTUNG

Durchmesser und Mindestabstände eines Stifts – Stabdübel oder Bolzen – und
was er rechtwinklig zu seiner Achse im Holz trägt, nach SIA 265:2012, 6.1.4,
6.2 und 6.3: Lochleibungsfestigkeit (Tabelle 18), Fliessmoment (87), Beiwert
der Reihe (86), Hilfswert k_β je Scherfuge und Widerstand (88).
[[opencivil.verbindungen.mittel.stabduebel#Stifttrag|Stifttrag]] rechnet, [[opencivil.verbindungen.mittel.stabduebel#stifttrag_schreiben|stifttrag_schreiben]] schreibt dasselbe in
die Herleitung.


## DIE LAGEN

Wie Holz und Blech aufeinander folgen, bestimmt k_β: Bleche in Schlitzen
([[opencivil.verbindungen.mittel.stabduebel#Holzlagen|Holzlagen]]), je eines aussen ([[opencivil.verbindungen.mittel.stabduebel#Aussenlagen|Aussenlagen]]) oder Holz an Holz
([[opencivil.verbindungen.mittel.holz_an_holz|.holz_an_holz]]). Jede Lage nennt ihre Klasse von [[opencivil.verbindungen.mittel.stabduebel#Stifttrag|Stifttrag]].

DER HILFSWERT k_β:
Immer nach Anhang A.1, Tabelle 42: er enthält die vereinfachte Tabelle 19 und
ist nie ungünstiger. Eine Fuge am Seitenholz (A) hat den Knick bei t_1,1, eine
am Mittelholz (B) wächst geradlinig bis t_2,2.


## MEHRERE BLECHE

Die Norm gibt k_β nur, wo t_2 ≥ 2·t_1 (Fuge A) und t_1 ≥ 0.35·t_2 (Fuge B)
ist. Ausserhalb gilt er nur, wo beide Hölzer ihre volle Dicke haben: dann
versagt überall der Stahl, und k_β ist 2 (nach Vorgabe, nicht nachgeschlagen).
Sonst gibt es keinen Widerstand ([[opencivil.verbindungen.mittel.stabduebel#Stifttrag.ohne_formel|Stifttrag.ohne_formel]]).


## EIN STIFT ALLEIN IN SEINER REIHE

(86) gibt für n = 1 weniger als eins, Tabelle 17 nennt 1.0: es gilt die Tabelle.


## EINHEITEN

Die Formeln der Norm sind an mm und N gebunden, die Rohdichte an kg/m³:
[[opencivil.verbindungen.mittel.stabduebel#Stifttrag|Stifttrag]] rechnet in ihnen und gibt SI-Basis zurück.

## Inhalt

### Stiftgroesse

```python
class Stiftgroesse(Wahl)
```

Der Durchmesser eines Stifts – die Norm lässt 6 bis 30 mm zu (6.2.1.1).

#### Stiftgroesse.d

```python
@property
def d(self) -> float
```

In mm.

#### Stiftgroesse.mindest

```python
@property
def mindest(self) -> 'Holzabstaende'
```

Die Mindestabstände in mm (Tabelle 20), Rand und Ende je als beansprucht.

#### Stiftgroesse.regel

```python
@property
def regel(self) -> 'Holzabstaende'
```

Womit gerechnet wird, wo niemand eigene Abstände wählt, in mm: die
Mindestabstände, quer zur Faser 4 statt 3 Durchmesser, auf 5 mm
aufgerundet (nach Vorgabe, nicht nachgeschlagen).

### Stabduebelgroesse

```python
class Stabduebelgroesse(Stiftgroesse)
```

Ein Stabdübel, satt im Holz.

- `D8 = ('8', '⌀8')`
- `D10 = ('10', '⌀10')`
- `D12 = ('12', '⌀12')`
- `D16 = ('16', '⌀16')`
- `D20 = ('20', '⌀20')`
- `D24 = ('24', '⌀24')`

### Bolzengroesse

```python
class Bolzengroesse(Stiftgroesse)
```

Ein Bolzen mit Mutter und zwei Unterlagsscheiben: er trägt wie ein Stabdübel (6.3.1.2).

- `M12 = 'M12'`
- `M16 = 'M16'`
- `M20 = 'M20'`
- `M24 = 'M24'`

### Holzabstaende

```python
class Holzabstaende(NamedTuple)
```

Abstände in mm: a_1 untereinander längs der Faser, a_2 quer dazu, a_3 zum
Hirnholz, a_4 zum Rand quer zur Faser.

- `a_1: float`
- `a_2: float`
- `a_3: float`
- `a_4: float`

### Stift

```python
@dataclass(frozen=True)
class Stift
```

Ein Stabdübel oder Bolzen, wie er gewählt ist.

- `groesse: Stiftgroesse`
- `f_uk: float` – Seine Zugfestigkeit, Pa.

#### Stift.name

```python
@property
def name(self) -> str
```

#### Stift.d

```python
@property
def d(self) -> float
```

#### Stift.d_0

```python
@property
def d_0(self) -> float
```

Das Loch im Blech.

#### Stift.d_holz

```python
@property
def d_holz(self) -> float
```

Das Loch im Holz: ein Stabdübel sitzt satt darin, ein Bolzen mit Spiel.

### Holzlagen

```python
@dataclass(frozen=True)
class Holzlagen
```

Wie die Bleche ein Holz teilen: aussen zwei Seitenhölzer, dazwischen Mittelhölzer, m.

- `bleche: int`
- `t_1: float`
- `t_2: float` – Die Dicke eines Mittelholzes – 0 bei einem Blech.

#### Holzlagen.dicke

```python
@property
def dicke(self) -> float
```

Alles Holz zusammen, ohne die Schlitze.

#### Holzlagen.fugen

```python
@property
def fugen(self) -> int
```

#### Holzlagen.fugen_innen

```python
@property
def fugen_innen(self) -> int
```

Die Fugen B an den Mittelhölzern; die zwei äusseren sind die Fugen A.

#### Holzlagen.im_bereich

```python
@property
def im_bereich(self) -> bool
```

Ob Tabelle 42 für diese Teilung k_β gibt.

#### Holzlagen.trag

```python
@property
def trag(self) -> 'type[Stifttrag]'
```

### Aussenlagen

```python
@dataclass(frozen=True)
class Aussenlagen
```

Ein Holz der Dicke `dicke` zwischen zwei Blechen, m.

- `dicke: float`
- `bleche: ClassVar[int] = 2`
- `fugen: ClassVar[int] = 2`

#### Aussenlagen.trag

```python
@property
def trag(self) -> 'type[Stifttrag]'
```

### Lochwand

```python
@dataclass(frozen=True)
class Lochwand
```

Ein Holz am Stift, unter einer Kraft im Winkel `alpha` (Grad) zu seiner
Faser – je Zwischenwert der Norm eine Eigenschaft, in mm und N/mm².

- `d: float`
- `rho_k: float`
- `laubholz: bool`
- `n: int` – Wie viele Stifte in ihm hintereinander in Faserrichtung stehen.
- `a_1: float` – Ihr Abstand, m.
- `alpha: float`

#### Lochwand.f_h_0

```python
@property
def f_h_0(self) -> float
```

#### Lochwand.quer

```python
@property
def quer(self) -> float
```

Der Grundwert im Nenner von f_h,90,k: 0.90 bei Laubholz, sonst 1.35.

#### Lochwand.f_h_90

```python
@property
def f_h_90(self) -> float
```

#### Lochwand.f_h

```python
@property
def f_h(self) -> float
```

Schräg zur Faser geradlinig zwischen beiden (Tabelle 18, Fussnote).

#### Lochwand.k_red

```python
@property
def k_red(self) -> float
```

### Stifttrag

```python
@dataclass(frozen=True)
class Stifttrag
```

Was ein Stift trägt, für η_w = η_t = 1, in mm und N. Je Art der `lagen`
eine Klasse mit ihrem k_β.

- `stift: Stift`
- `lagen: Any`
- `waende: Tuple[Lochwand, ...]` – Die Hölzer, das Seitenholz zuerst: seine Lochleibungsfestigkeit steht in (88).

#### Stifttrag.d

```python
@property
def d(self) -> float
```

#### Stifttrag.f_h

```python
@property
def f_h(self) -> float
```

#### Stifttrag.M_u

```python
@property
def M_u(self) -> float
```

#### Stifttrag.grunddicke

```python
@property
def grunddicke(self) -> float
```

√(f_u,k/f_h,k) · d^0.8: das Mass, in dem Tabelle 42 die Holzdicken zählt, mm.

#### Stifttrag.grunddicke_in

```python
def grunddicke_in(self, wand: Lochwand) -> float
```

#### Stifttrag.k_summe

```python
@property
def k_summe(self) -> float
```

p · k_β über alle Fugen.

#### Stifttrag.duktil

```python
@property
def duktil(self) -> bool
```

Ob der Stift sich biegt, bevor das Holz bricht (Tabelle 16).

#### Stifttrag.ohne_formel

```python
@property
def ohne_formel(self) -> bool
```

Ob die Norm für diese Lagen kein k_β gibt.

#### Stifttrag.k_red

```python
@property
def k_red(self) -> float
```

Der kleinste aller Hölzer (6.1.4.2).

#### Stifttrag.R

```python
@property
def R(self) -> float
```

Der Widerstand eines Stifts, N.

#### Stifttrag.hilfswerte_schreiben

```python
def hilfswerte_schreiben(self, p: Protokoll, w: Zwischenwerte, d: Wert, f_uk: Wert, f_h: Sequence[Wert]) -> Wert
```

Die Holzdicken und k_β je Fuge – und ihre Summe p·k_β. `f_h` je Holz, wie `waende`.

#### Stifttrag.dicke_schreiben

```python
def dicke_schreiben(self, p: Protokoll, w: Zwischenwerte, name: str, symbol: str, beiwert: float, zahlen: Any, titel: str, stelle: str) -> Wert
```

Eine Holzdicke der Tabelle 42: `beiwert` · [[opencivil.verbindungen.mittel.stabduebel#Stifttrag.grunddicke|grunddicke]].

### Schlitztrag

```python
@dataclass(frozen=True)
class Schlitztrag(Stifttrag)
```

Mit Blechen in Schlitzen ([[opencivil.verbindungen.mittel.stabduebel#Holzlagen|Holzlagen]]).

- `lagen: Holzlagen`

#### Schlitztrag.t_knick

```python
@property
def t_knick(self) -> float
```

t_1,1: dünner versagt das Seitenholz nur auf Lochleibung.

#### Schlitztrag.t_voll

```python
@property
def t_voll(self) -> float
```

t_1,2 und t_2,2: ab hier fliesst der Stift, dickeres Holz bringt nichts mehr.

#### Schlitztrag.k_aussen

```python
@property
def k_aussen(self) -> float
```

k_β einer Fuge am Seitenholz.

#### Schlitztrag.k_innen

```python
@property
def k_innen(self) -> float
```

k_β einer Fuge an einem Mittelholz.

#### Schlitztrag.ohne_formel

```python
@property
def ohne_formel(self) -> bool
```

Ob die Norm für diese Teilung kein k_β gibt – siehe Dateikopf.

#### Schlitztrag.duktil

```python
@property
def duktil(self) -> bool
```

#### Schlitztrag.k_summe

```python
@property
def k_summe(self) -> float
```

p · k_β über alle Fugen.

#### Schlitztrag.hilfswerte_schreiben

```python
def hilfswerte_schreiben(self, p, w, d, f_uk, f_h) -> Wert
```

### Aussentrag

```python
@dataclass(frozen=True)
class Aussentrag(Stifttrag)
```

Zwischen zwei Blechen aussen ([[opencivil.verbindungen.mittel.stabduebel#Aussenlagen|Aussenlagen]]): k_β wächst geradlinig bis t_2,2.

- `lagen: Aussenlagen`

#### Aussentrag.t_voll

```python
@property
def t_voll(self) -> float
```

t_2,2: ab hier fliesst der Stift, mm.

#### Aussentrag.duktil

```python
@property
def duktil(self) -> bool
```

#### Aussentrag.k_summe

```python
@property
def k_summe(self) -> float
```

#### Aussentrag.hilfswerte_schreiben

```python
def hilfswerte_schreiben(self, p, w, d, f_uk, f_h) -> Wert
```

### blechanteil

```python
def blechanteil(lagen: Any, je_winkel: Sequence[Stifttrag]) -> float
```

Wie viel der ganzen Kraft das am stärksten belastete Blech bekommt: es
zählen die Fugen an seinen beiden Seiten, je mit ihrem k_β. Aussen liegt
eine Fuge A und eine B, innen zwei B; das Grösste aus `je_winkel`.

### verschiebungsmodul

```python
def verschiebungsmodul(d: float, rho_k: float, beiwert: int=6) -> float
```

K_ser längs der Faser je Stift und Fuge (Tabelle 21), N/mm; `d` in mm –
der `beiwert` ist 6 bei Stahl–Holz und 3 bei Holz–Holz.

### Wandwerte

```python
class Wandwerte(NamedTuple)
```

Was die Herleitung zu einer [[opencivil.verbindungen.mittel.stabduebel#Lochwand|Lochwand]] braucht.

- `rho_k: Wert`
- `a_1: Optional[Wert]` – Nur, wo mehrere Stifte hintereinander stehen.
- `ort: str` – Welches Holz – leer, wo es nur eines gibt.
- `alpha: Wert` – Der Winkel der Kraft zu seiner Faser.

### stifttrag_schreiben

```python
def stifttrag_schreiben(p: Protokoll, w: Zwischenwerte, s: Stifttrag, *, d: Wert, f_uk: Wert, werte: Sequence[Wandwerte], eta: Wert) -> Wert
```

Der Widerstand eines Stifts mit seiner Herleitung, mit dem Beiwert
`eta` des Holzes – `werte` je Holz, wie [[opencivil.verbindungen.mittel.stabduebel#Stifttrag|Stifttrag.waende]].

### reihe_schreiben

```python
def reihe_schreiben(p: Protokoll, w: Zwischenwerte, wert: float, n: int, x: Wandwerte, d: Wert) -> Wert
```

k_red von `n` Stiften hintereinander (6.1.4.2), mit seiner Herleitung: er gilt auch für Nägel.

### _lochleibung_schreiben

```python
def _lochleibung_schreiben(p: Protokoll, w: Zwischenwerte, s: Lochwand, x: Wandwerte, welches: str, d: Wert) -> Wert
```

f_h,α,k eines Holzes; `welches` ist im Index seine Nummer, etwa «1,».


## Konstanten

- `TABELLE_18 = 'SIA 265:2012, 6.1.4.3, Tabelle 18'`
- `TABELLE_20 = 'SIA 265:2012, 6.2.1.2, Tabelle 20'`
- `TABELLE_21 = 'SIA 265:2012, 6.2.1.4, Tabelle 21'`
- `REFERENZ_FLIESSMOMENT = 'SIA 265:2012, 6.1.4.4, (87)'`
- `REFERENZ_REIHE = 'SIA 265:2012, 6.1.4.2, (86)'`
- `REFERENZ_EINS = 'SIA 265:2012, 6.1.4.2, Tabelle 17'`
- `REFERENZ_WIDERSTAND = 'SIA 265:2012, 6.2.1.1, (88)'`
- `REFERENZ_FUGE = {'einzeln': 'SIA 265:2012, Tabelle 42, (129)', 'aussen': 'SIA 265:201…`
- `K_ALPHA = 0.73` – Der Beiwert k_α in (88): er enthält γ_M und η_M.
- `LOCHSPIEL = 0.001` – Um so viel darf das Loch grösser sein als der Stift, m: im Blech (8.5.4) und bei Bolzen auch im Holz (6.3.1.1).

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.core.wert]]

## Gebraucht von

- [[opencivil.projekt.verbindung_holz]]
- [[opencivil.verbindungen.arten.aussenbleche]]
- [[opencivil.verbindungen.arten.gekreuzt]]
- [[opencivil.verbindungen.arten.holz_an_blech]]
- [[opencivil.verbindungen.arten.holzende]]
- [[opencivil.verbindungen.arten.lochblech]]
- [[opencivil.verbindungen.arten.mit_bolzen]]
- [[opencivil.verbindungen.arten.schlitzblech]]
- [[opencivil.verbindungen.bausteine]]
- [[opencivil.verbindungen.mittel.holz_an_holz]]
- [[opencivil.verbindungen.mittel.nagel]]
- [[opencivil.verbindungen.nachweise_holz]]
- [[opencivil.verbindungen.nachweise_nagel]]
- [[opencivil.web.verbindungsdaten]]

## Formeln aus diesem Modul

- [[Beiwert mehrerer Stabdübel hintereinander]] · `reihe_schreiben`
- [[Fliessmoment eines Stabdübels]] · `stifttrag_schreiben`
- [[Hilfswert eines dünnen Seitenholzes]] · `Schlitztrag.hilfswerte_schreiben`
- [[Hilfswert eines Holzes zwischen zwei Blechen]] · `Aussentrag.hilfswerte_schreiben`
- [[Hilfswert eines Mittelholzes]] · `Schlitztrag.hilfswerte_schreiben`
- [[Hilfswert eines Seitenholzes]] · `Schlitztrag.hilfswerte_schreiben`
- [[Hilfswerte aller Scherfugen, ein Blech]] · `Aussentrag.hilfswerte_schreiben`
- [[Hilfswerte aller Scherfugen, ein Blech]] · `Schlitztrag.hilfswerte_schreiben`
- [[Hilfswerte aller Scherfugen, mehrere Bleche]] · `Schlitztrag.hilfswerte_schreiben`
- [[Holzdicke für vollen Widerstand]] · `Stifttrag.dicke_schreiben`
- [[Holzdicke, ab der ein Stabdübel sich biegt]] · `Stifttrag.dicke_schreiben`
- [[Lochleibungsfestigkeit längs der Faser]] · `_lochleibung_schreiben`
- [[Lochleibungsfestigkeit quer zur Faser]] · `_lochleibung_schreiben`
- [[Lochleibungsfestigkeit schräg zur Faser]] · `_lochleibung_schreiben`
- [[Widerstand eines Stabdübels im Holz]] · `stifttrag_schreiben`
