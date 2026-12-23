---
erzeugt: 8a1e6acef623
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/mittel/stabduebel.py
> Stabdübel im Holz mit Schlitzblechen.
> Paket [[opencivil.verbindungen.mittel]] · [Quelltext](../../opencivil/verbindungen/mittel/stabduebel.py)

## VERANTWORTUNG

Durchmesser und Mindestabstände eines Stabdübels und was er rechtwinklig zu
seiner Achse in einem Holz mit eingeschlitzten Blechen trägt, nach SIA
265:2012, 6.1.4 und 6.2: Lochleibungsfestigkeit (Tabelle 18), Fliessmoment
(87), Beiwert der Reihe (86), Hilfswert k_β je Scherfuge und Widerstand (88).
[[opencivil.verbindungen.nachweise_holz#stifttrag|stifttrag]] rechnet, [[opencivil.verbindungen.mittel.stabduebel#stifttrag_schreiben|stifttrag_schreiben]] schreibt dasselbe in
die Herleitung.

DER HILFSWERT k_β:
Immer nach Anhang A.1, Tabelle 42: er enthält die vereinfachte Tabelle 19 und
ist nie ungünstiger. Eine Fuge am Seitenholz (A) hat den Knick bei t_1,1, eine
am Mittelholz (B) wächst geradlinig bis t_2,2.


## MEHRERE BLECHE

Die Norm gibt k_β nur, wo t_2 ≥ 2·t_1 (Fuge A) und t_1 ≥ 0.35·t_2 (Fuge B)
ist. Ausserhalb gilt er nur, wo beide Hölzer ihre volle Dicke haben: dann
versagt überall der Stahl, und k_β ist 2 (nach Vorgabe, nicht nachgeschlagen).
Sonst gibt es keinen Widerstand ([[opencivil.verbindungen.mittel.stabduebel#Stifttrag.ohne_formel|Stifttrag.ohne_formel]]).


## EIN STABDÜBEL ALLEIN IN SEINER REIHE

(86) gibt für n = 1 weniger als eins, Tabelle 17 nennt 1.0: es gilt die Tabelle.


## EINHEITEN

Die Formeln der Norm sind an mm und N gebunden, die Rohdichte an kg/m³:
[[opencivil.verbindungen.mittel.stabduebel#Stifttrag|Stifttrag]] rechnet in ihnen und gibt SI-Basis zurück.

## Inhalt

### Stabduebelgroesse

```python
class Stabduebelgroesse(Wahl)
```

Der Durchmesser eines Stabdübels – die Norm lässt 6 bis 30 mm zu (6.2.1.1).

- `D8 = ('8', '⌀8')`
- `D10 = ('10', '⌀10')`
- `D12 = ('12', '⌀12')`
- `D16 = ('16', '⌀16')`
- `D20 = ('20', '⌀20')`
- `D24 = ('24', '⌀24')`

#### Stabduebelgroesse.d

```python
@property
def d(self) -> float
```

In mm.

#### Stabduebelgroesse.mindest

```python
@property
def mindest(self) -> 'Holzabstaende'
```

Die Mindestabstände in mm (Tabelle 20), Rand und Ende je als beansprucht.

#### Stabduebelgroesse.regel

```python
@property
def regel(self) -> 'Holzabstaende'
```

Womit gerechnet wird, wo niemand eigene Abstände wählt, in mm: die
Mindestabstände, quer zur Faser 4 statt 3 Durchmesser, auf 5 mm
aufgerundet (nach Vorgabe, nicht nachgeschlagen).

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

### Stabduebel

```python
@dataclass(frozen=True)
class Stabduebel
```

Ein Stabdübel, wie er gewählt ist.

- `groesse: Stabduebelgroesse`
- `f_uk: float` – Seine Zugfestigkeit, Pa.

#### Stabduebel.name

```python
@property
def name(self) -> str
```

#### Stabduebel.d

```python
@property
def d(self) -> float
```

#### Stabduebel.d_0

```python
@property
def d_0(self) -> float
```

Das Loch im Blech.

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

### Stifttrag

```python
@dataclass(frozen=True)
class Stifttrag
```

Was ein Stabdübel unter einer Kraft im Winkel `alpha` (Grad) zur Faser
trägt, für η_w = η_t = 1 – je Zwischenwert der Norm eine Eigenschaft, in
mm und N.

- `stift: Stabduebel`
- `lagen: Holzlagen`
- `rho_k: float`
- `laubholz: bool`
- `n: int` – Wie viele hintereinander in Faserrichtung stehen.
- `a_1: float` – Ihr Abstand, m.
- `alpha: float`

#### Stifttrag.d

```python
@property
def d(self) -> float
```

#### Stifttrag.f_h_0

```python
@property
def f_h_0(self) -> float
```

#### Stifttrag.quer

```python
@property
def quer(self) -> float
```

Der Grundwert im Nenner von f_h,90,k: 0.90 bei Laubholz, sonst 1.35.

#### Stifttrag.f_h_90

```python
@property
def f_h_90(self) -> float
```

#### Stifttrag.f_h

```python
@property
def f_h(self) -> float
```

Schräg zur Faser geradlinig zwischen beiden (Tabelle 18, Fussnote).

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

#### Stifttrag.t_knick

```python
@property
def t_knick(self) -> float
```

t_1,1: dünner versagt das Seitenholz nur auf Lochleibung.

#### Stifttrag.t_voll

```python
@property
def t_voll(self) -> float
```

t_1,2 und t_2,2: ab hier fliesst der Stabdübel, dickeres Holz bringt nichts mehr.

#### Stifttrag.k_aussen

```python
@property
def k_aussen(self) -> float
```

k_β einer Fuge am Seitenholz.

#### Stifttrag.k_innen

```python
@property
def k_innen(self) -> float
```

k_β einer Fuge an einem Mittelholz.

#### Stifttrag.ohne_formel

```python
@property
def ohne_formel(self) -> bool
```

Ob die Norm für diese Teilung kein k_β gibt – siehe Dateikopf.

#### Stifttrag.duktil

```python
@property
def duktil(self) -> bool
```

Ob der Stabdübel sich biegt, bevor das Holz bricht (Tabelle 16).

#### Stifttrag.k_summe

```python
@property
def k_summe(self) -> float
```

p · k_β über alle Fugen.

#### Stifttrag.k_red

```python
@property
def k_red(self) -> float
```

#### Stifttrag.R

```python
@property
def R(self) -> float
```

Der Widerstand eines Stabdübels, N.

### blechanteil

```python
def blechanteil(lagen: Holzlagen, je_winkel: List[Stifttrag]) -> float
```

Wie viel der ganzen Kraft das am stärksten belastete Blech bekommt: es
zählen die Fugen an seinen beiden Seiten, je mit ihrem k_β. Aussen liegt
eine Fuge A und eine B, innen zwei B; das Grösste aus `je_winkel`.

### verschiebungsmodul

```python
def verschiebungsmodul(d: float, rho_k: float) -> float
```

K_ser längs der Faser je Stabdübel und Fuge Stahl–Holz (Tabelle 21), N/mm; `d` in mm.

### stifttrag_schreiben

```python
def stifttrag_schreiben(p: Protokoll, w: Zwischenwerte, s: Stifttrag, *, d: Wert, f_uk: Wert, rho_k: Wert, a_1: Optional[Wert], eta: Wert) -> Wert
```

Der Widerstand eines Stabdübels mit seiner Herleitung, mit dem Beiwert
`eta` des Holzes – `a_1` nur, wo mehrere hintereinander stehen.

### _hilfswerte_schreiben

```python
def _hilfswerte_schreiben(p: Protokoll, w: Zwischenwerte, s: Stifttrag, d: Wert, f_uk: Wert, f_h: Wert) -> Wert
```

Die Holzdicken und k_β je Fuge – und ihre Summe p·k_β.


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
- `LOCHSPIEL = 0.001` – Um so viel darf das Loch im Blech grösser sein als der Stabdübel, m (8.5.4).

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.core.wert]]

## Gebraucht von

- [[opencivil.projekt.verbindung]]
- [[opencivil.verbindungen.arten.schlitzblech]]
- [[opencivil.verbindungen.bausteine]]
- [[opencivil.verbindungen.nachweise_holz]]
- [[opencivil.web.verbindungsdaten]]

## Formeln aus diesem Modul

- [[Beiwert mehrerer Stabdübel hintereinander]] · `stifttrag_schreiben`
- [[Fliessmoment eines Stabdübels]] · `stifttrag_schreiben`
- [[Hilfswert eines dünnen Seitenholzes]] · `_hilfswerte_schreiben`
- [[Hilfswert eines Mittelholzes]] · `_hilfswerte_schreiben`
- [[Hilfswert eines Seitenholzes]] · `_hilfswerte_schreiben`
- [[Hilfswerte aller Scherfugen, ein Blech]] · `_hilfswerte_schreiben`
- [[Hilfswerte aller Scherfugen, mehrere Bleche]] · `_hilfswerte_schreiben`
- [[Holzdicke für vollen Widerstand]] · `_hilfswerte_schreiben`
- [[Holzdicke, ab der ein Stabdübel sich biegt]] · `_hilfswerte_schreiben`
- [[Lochleibungsfestigkeit längs der Faser]] · `stifttrag_schreiben`
- [[Lochleibungsfestigkeit quer zur Faser]] · `stifttrag_schreiben`
- [[Lochleibungsfestigkeit schräg zur Faser]] · `stifttrag_schreiben`
- [[Widerstand eines Stabdübels im Holz]] · `stifttrag_schreiben`
