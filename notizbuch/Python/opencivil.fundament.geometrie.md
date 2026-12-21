---
erzeugt: 3725ce963419
art: modul
tags: [modul]
---
> [!abstract] opencivil/fundament/geometrie.py
> die Form eines Fundaments: Volumen, Höhe, Querschnitte.
> Paket [[opencivil.fundament]] · [Quelltext](../../opencivil/fundament/geometrie.py)

## VERANTWORTUNG

Was die Rechnung von der Form weiss, aus den Abmessungen allein: das
Volumen des Betons und der Auflast, die Höhe über jedem Punkt der Sohle,
der Querschnitt an einem Schnitt als Breite über der Höhe
([[opencivil.fundament.geometrie#Querschnittsform|Querschnittsform]]) und die mittlere Höhe längs eines Schnitts, mit
der die Querkraft rechnet. Keine Last und keine Norm.


## DIE FORMEN ([[opencivil.fundament.geometrie#Form|Form]])

Die Sohle ist ein Rechteck B_x × B_y um die Stützenachse, beim Streifen die
Breite B um die Wandachse, je Meter Länge. Die Höhe h misst von der Sohle
bis zur Oberkante an der Stütze.

- Quader: senkrechte Seiten, oben eben.
- Trog: oben eben, die Seiten geneigt und oben breiter – unten die Sohle,
  oben je Seite um u = h/tan α mehr. Der Überstand liegt auf der geneigten
  Wand der Baugrube; gepresst wird nur die Sohle.
- Anzug: die Oberseite fällt von der Stütze gegen den Rand auf die
  Randhöhe h_R, um die Stütze liegt ein ebener Absatz a_A. Beim
  Einzelfundament ein Walmdach: an jedem Punkt gilt die steilere Richtung,
  h(x, y) = h − (h − h_R) · max(t_x; t_y), mit t von 0 am Absatz bis 1 am
  Rand.
- Vertiefung einer Bodenplatte der Dicke h_P: oben bündig mit der Platte,
  unten die Sohle; die Seiten senkrecht oder geneigt, an der Unterkante der
  Platte je Seite um u = (h − h_P)/tan α breiter. Beim Einzelfundament
  liegt die Platte ringsum, beim Streifen auf einer oder beiden Seiten; eine
  Seite ohne Platte ist senkrecht. Zur Vertiefung zählt, was über ihrem
  Umriss an der Unterkante der Platte liegt, die Platte darüber
  eingeschlossen.


## DER ANSCHNITT

Der Schnitt der Biegung liegt am Rand der Stütze, c/2 von der Achse. Eine
runde Stütze zählt als das Quadrat gleicher Fläche, mit der Seite
√π/2 · D (nach Vorgabe, nicht nachgeschlagen).


## KOORDINATEN UND EINHEITEN

x und y in der Sohle von der Stützen- oder Wandachse, z von der Sohle nach
oben; alles in m. Der Streifen hat kein y: seine Breite in y ist 1 m, und
alles gilt je Meter.

## Inhalt

### Form

```python
class Form(Wahl)
```

Die Form des Fundaments – siehe Dateikopf.

- `QUADER = ('quader', T('Quader'), T('Freistehend, mit senkrechten Seiten'))`
- `TROG = ('trog', T('Trog'), T('Freistehend, die Seiten geneigt, oben breiter …`
- `ANZUG = ('anzug', T('Anzug'), T('Freistehend, die Oberseite fällt gegen den R…`
- `VERTIEFUNG = ('vertiefung', T('Vertiefung der Bodenplatte'), T('In einer Bodenplat…`

### Seiten

```python
class Seiten(Wahl)
```

Die Seiten einer Vertiefung.

- `SENKRECHT = ('senkrecht', T('senkrecht'))`
- `GENEIGT = ('geneigt', T('geneigt'))`

### Stuetzenform

```python
class Stuetzenform(Wahl)
```

Der Querschnitt der Stütze.

- `RECHTECK = ('rechteck', T('rechteckig'))`
- `RUND = ('rund', T('rund'))`

### Plattenseiten

```python
class Plattenseiten(Wahl)
```

Wo die Bodenplatte an einem Streifen liegt.

- `BEIDE = ('beide', T('auf beiden Seiten'), '')`
- `EINE = ('eine', T('auf einer Seite'), T('Die Platte liegt auf der Seite +x, …`

### quer

```python
def quer(r: Richtung) -> Richtung
```

Die andere Richtung.

### statische_hoehe

```python
def statische_hoehe(h: float, c: float, durchmesser: float, davor: float=0.0) -> float
```

Von der gedrückten Seite bis zur Mitte eines Stabs: `h − c − davor − Ø/2`
– `davor` der Durchmesser der Lage, die näher am Rand liegt.

### Querschnittsform

```python
@dataclass(frozen=True)
class Querschnittsform
```

Ein Querschnitt als Breite über der Höhe: Paare `(z, b)` von unten nach
oben, dazwischen linear – ein Rechteck, ein Trapez, ein Walmdach im
Schnitt. Was er hat (Fläche, Schwerpunkt, Trägheitsmoment) und wie tief
ein Spannungsblock gegebener Fläche von oben oder von unten reicht.

- `punkte: Tuple[Tuple[float, float], ...]`

#### Querschnittsform.hoehe

```python
@property
def hoehe(self) -> float
```

#### Querschnittsform.breite_unten

```python
@property
def breite_unten(self) -> float
```

#### Querschnittsform.breite_oben

```python
@property
def breite_oben(self) -> float
```

#### Querschnittsform.rechteck

```python
@property
def rechteck(self) -> Optional[float]
```

Die Breite, wo sie über die ganze Höhe gleich ist – sonst `None`.

#### Querschnittsform.breite

```python
def breite(self, z: float) -> float
```

Die Breite auf der Höhe `z`, linear zwischen den Punkten.

#### Querschnittsform.integral

```python
def integral(self, potenz: int, unten: float=0.0, oben: Optional[float]=None) -> float
```

`∫ z^potenz · b(z) dz` von `unten` bis `oben` – je Stück nach
Simpson, das bei linearer Breite bis `potenz = 2` genau ist.

#### Querschnittsform.flaeche

```python
@property
def flaeche(self) -> float
```

#### Querschnittsform.schwerpunkt

```python
@property
def schwerpunkt(self) -> float
```

Die Höhe des Schwerpunkts über der Unterkante.

#### Querschnittsform.traegheit

```python
@property
def traegheit(self) -> float
```

Das Trägheitsmoment um die waagrechte Achse durch den Schwerpunkt.

#### Querschnittsform.block

```python
def block(self, flaeche: float, *, von_oben: bool) -> Optional[Tuple[float, float]]
```

Der Spannungsblock der Fläche `flaeche`, von oben oder von unten:
seine Tiefe `a` und wie tief sein Schwerpunkt vom gedrückten Rand
liegt – `None`, wo der ganze Querschnitt dafür nicht reicht.

### Geometrie

```python
@dataclass(frozen=True)
class Geometrie
```

Die Form eines Fundaments in Zahlen, in m und rad – siehe Dateikopf.
`c_x`, `c_y` sind die Stütze, rund ihr Durchmesser; beim Streifen ist
`c_x` die Dicke der Wand, `B_y` und `c_y` sind 1 m. `platte_minus`
und `platte_plus` sagen beim Streifen in einer Bodenplatte, auf welcher
Seite in x die Platte liegt; beim Einzelfundament liegt sie ringsum.

- `form: Form`
- `B_x: float`
- `B_y: float`
- `h: float`
- `c_x: float`
- `c_y: float`
- `rund: bool = False`
- `streifen: bool = False`
- `h_R: float = 0.0`
- `a_A: float = 0.0`
- `alpha: float = SENKRECHT`
- `h_P: float = 0.0`
- `platte_minus: bool = True`
- `platte_plus: bool = True`

#### Geometrie.A

```python
@property
def A(self) -> float
```

Die Fläche der Sohle – beim Streifen je Meter.

#### Geometrie.B

```python
def B(self, r: Richtung) -> float
```

#### Geometrie.c

```python
def c(self, r: Richtung) -> float
```

#### Geometrie.A_stuetze

```python
@property
def A_stuetze(self) -> float
```

Der Querschnitt der Stütze – beim Streifen die Wand je Meter.

#### Geometrie.anschnitt

```python
def anschnitt(self, r: Richtung) -> float
```

Wie weit der Schnitt der Biegung von der Achse liegt: am Rand der
Stütze, bei einer runden am Rand des flächengleichen Quadrats.

#### Geometrie.ausladung

```python
def ausladung(self, r: Richtung) -> float
```

Vom Anschnitt bis zum Rand der Sohle.

#### Geometrie.geneigt

```python
@property
def geneigt(self) -> bool
```

Ob Trog oder Vertiefung geneigte Seiten haben.

#### Geometrie.hoehe_der_neigung

```python
@property
def hoehe_der_neigung(self) -> float
```

Wie hoch die geneigte Seite reicht: am Trog h, an der Vertiefung h − h_P.

#### Geometrie.u

```python
@property
def u(self) -> float
```

Was eine geneigte Seite oben mehr ausgreift als die Sohle – senkrecht null.

#### Geometrie.seiten_mit_platte

```python
@property
def seiten_mit_platte(self) -> int
```

Beim Streifen in einer Bodenplatte: auf wie vielen Seiten die Platte liegt.

#### Geometrie.breite_oben

```python
def breite_oben(self, r: Richtung) -> float
```

Wie breit das Fundament oben ist, in Richtung `r`: am Trog um 2·u
breiter als die Sohle, an der Vertiefung um u je Seite mit Platte;
der Streifen hat quer 1 m.

#### Geometrie.A_oben

```python
@property
def A_oben(self) -> float
```

Die Fläche oben – beim Streifen je Meter.

#### Geometrie._absatz

```python
def _absatz(self, r: Richtung) -> float
```

Am Anzug: wie weit die ebene Oberseite von der Achse reicht.

#### Geometrie.neigung_t

```python
def neigung_t(self, r: Richtung, s: float) -> float
```

Am Anzug: t im Abstand `s` von der Achse, 0 am Absatz, 1 am Rand.

#### Geometrie.hoehe

```python
def hoehe(self, x: float, y: float=0.0) -> float
```

Die Höhe des Betons über dem Punkt (x, y) der Sohle.

#### Geometrie.hoehe_im_schnitt

```python
def hoehe_im_schnitt(self, r: Richtung, s: float) -> float
```

Die grösste Höhe auf dem Schnitt quer zu `r` im Abstand `s`.

#### Geometrie.mittlere_hoehe

```python
def mittlere_hoehe(self, r: Richtung, s: float) -> float
```

Die Höhe auf dem Schnitt quer zu `r` im Abstand `s`, gemittelt
über die Breite der Sohle – am Walmdach kleiner als die grösste.

#### Geometrie._anzug_integral

```python
def _anzug_integral(self) -> float
```

∫ max(t_x; t_y) dA über die Sohle – beim Streifen ∫ t_x dx je Meter.

#### Geometrie._stumpf

```python
def _stumpf(self, hoehe: float) -> float
```

Der Stumpf von der Sohle bis `hoehe`, oben um u je geneigte Seite breiter.

#### Geometrie.volumen

```python
@property
def volumen(self) -> float
```

Das Volumen des Betons – beim Streifen je Meter.

#### Geometrie.auflast_im_schnitt

```python
@property
def auflast_im_schnitt(self) -> List[Tuple[float, float]]
```

Wo im Schnitt durch die Achse in x Boden über dem Fundament liegt, je
von bis in x: neben der Stütze bis zum Rand oben. In einer Bodenplatte
liegt er nur ausserhalb der Aussenwand – am Streifen mit der Platte
auf einer Seite auf der anderen, von der Wand bis zum Rand, sonst
nirgends (Benutzer, 2026-12-21).

#### Geometrie.auflastvolumen

```python
def auflastvolumen(self, h_A: float) -> float
```

Die Auflast über dem Fundament bis `h_A` über seiner Oberkante an der
Stütze, ohne die Stütze – am Anzug dazu, was über der fallenden
Oberseite bis zu ihrer Höhe an der Stütze liegt. In einer Bodenplatte
nur, wo [[opencivil.fundament.geometrie#Geometrie.auflast_im_schnitt|auflast_im_schnitt]] sie hat: dort trägt sie nur der
Streifen, je Meter.

#### Geometrie._einseitig

```python
@property
def _einseitig(self) -> int
```

Beim Streifen mit Platte auf einer Seite: +1 oder −1, die Seite der Platte – sonst 0.

#### Geometrie.volumen_moment_x

```python
@property
def volumen_moment_x(self) -> float
```

∫x dV des Betons: null, wo das Fundament symmetrisch ist. Beim Streifen
mit Platte auf einer Seite liegt jenseits von B/2 der Keil der
geneigten Seite und die Platte darüber.

#### Geometrie.auflast_moment_x

```python
def auflast_moment_x(self, h_A: float) -> float
```

∫x dV der Auflast bis `h_A` – wie [[opencivil.fundament.geometrie#Geometrie.volumen_moment_x|volumen_moment_x]] nur
einseitig nicht null: dort liegt sie auf der Seite ohne Platte
([[opencivil.fundament.geometrie#Geometrie.auflast_im_schnitt|auflast_im_schnitt]]).

#### Geometrie.querschnitt

```python
def querschnitt(self, r: Richtung, s: float) -> Querschnittsform
```

Der Querschnitt quer zu `r` im Abstand `s` von der Achse, über die
ganze Breite des Fundaments – beim Streifen 1 m.

### _ohne_doppelte

```python
def _ohne_doppelte(punkte: Tuple[Tuple[float, float], ...]) -> Querschnittsform
```

Die Punkte ohne Stücke der Höhe null – eine senkrechte Seite gibt kein Trapez.

### pruefen

```python
def pruefen(g: Geometrie) -> List[str]
```

Was an der Form nicht stimmt, je ein Satz – leer, wo sie sich rechnen
lässt. Die Felder weisen das meiste schon ab; hier steht es, damit der
Kern nie mit einer unmöglichen Form rechnet.


## Konstanten

- `GENAU = 1e-12` – Wie genau der Spannungsblock gesucht wird, bezogen auf die Höhe des Querschnitts.
- `SENKRECHT = math.pi / 2.0` – Senkrecht: eine Neigung der Seiten von 90°.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.querschnitt.platte]]

## Gebraucht von

- [[opencivil.fundament.ausbildung]]
- [[opencivil.fundament.bauteil]]
- [[opencivil.fundament.biegung]]
- [[opencivil.fundament.gemeinsam]]
- [[opencivil.fundament.herleitung]]
- [[opencivil.fundament.konstruktiv]]
- [[opencivil.fundament.nachweise]]
- [[opencivil.fundament.schnitte]]
- [[opencivil.projekt.fundament]]
- [[opencivil.web.fundamentdaten]]
- [[opencivil.web.katalogdaten]]
