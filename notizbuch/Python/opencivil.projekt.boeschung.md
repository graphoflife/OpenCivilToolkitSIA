---
erzeugt: 747d9d51036c
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/boeschung.py
> eine Böschung, wie die Oberfläche sie beschreibt.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/boeschung.py)

## VERANTWORTUNG

Der [[opencivil.projekt.boeschung#BoeschungEintrag|BoeschungEintrag]]: eine Böschung im Schnitt, gezeichnet aus
Knoten – ihre Schichten, je die Linie ihrer Oberkante mit den Werten ihres
Bodens, ihr Grundwasserspiegel und der Spiegel nach einer raschen
Absenkung, die Gleitkreise von Hand, je ein
Mittelpunkt mit seinem Radius, die Gleitpolygone von Hand, je ein
Polygonzug, die Suchraster, je ein Viereck mit der Zahl seiner
Mittelpunkte und einem Bereich von Radien, die Lasten auf dem Gelände, die
Wände und die Anker, je eine Strecke von Knoten zu Knoten –, oder, als
unendlich lange Böschung, ihr Hang ([[opencivil.projekt.boeschung#HangEintrag|HangEintrag]]), dazu das
Verfahren der Kreise, die Zahlen des Nachweises, das Wasser und das
Erdbeben. Als speicherbare Datenklasse wie die Wand aus
Mauerwerk ([[opencivil.projekt.mauerwerk]]), mit dem Baukasten, der ohne
Oberfläche zeichnet. Gerechnet wird in [[opencivil.boeschung]].


## ALLES HÄNGT AN KNOTEN

Jede Linie ist ein Zug von Knoten. Liegen zwei Punkte genau aufeinander,
teilen sie einen Knoten ([[opencivil.projekt.netz]]): wer ihn
verschiebt, verschiebt beide – etwa den Fuss der Böschung in zwei
Schichten zugleich.


## KOORDINATEN UND EINHEITEN

x nach rechts, y nach oben, in m. Raumlasten in kN/m³, Kohäsion und
Scherfestigkeit in kPa, der Reibungswinkel in Grad.


## DER BODEN JE SCHICHT

γ über dem Grundwasser, γ_g unter ihm, gesättigt – statt γ_r im Plan vom
2026-11-27: so heisst die gesättigte Raumlast im Buch (Kap. 1.4), und unter
dem Wasser zählt γ' = γ_g − γ_w. Feucht wiegt ein Boden nie mehr als
gesättigt; das Feld γ weist eine grössere Zahl ab. Die Vorgaben wie beim
Pfahl – γ = 20 kN/m³, drainiert mit φ'_k = 30° und c'_k = 0, undrainiert
mit s_u,k = 50 kPa –, γ_g = 21 kN/m³ eins darüber: nach Vorgabe, nicht
nachgeschlagen.


## DER NACHWEIS

Für Kreise Bishop als Vorgabe, Fellenius zum Vergleich; ein Gleitpolygon
rechnet nach Janbu, ohne Wahl. Die Partialfaktoren des Bodens
nach SIA 267:2013, Tabelle 1, wie beim Grundbruch, und γ_R = 1.0, die untere
Grenze von Gl. (20) (Plan vom 2026-11-27). Ein Gleitkreis von Hand hat r =
10 m, bis man ihn ändert – nach Vorgabe, nicht nachgeschlagen. Das Wasser
ist eine Flüssigkeit des Projekts wie beim Grundbruch; es zählt nur, wo ein
Grundwasserspiegel gezeichnet ist.


## DIE SUCHE

Ein Suchraster hat 10 × 10 Mittelpunkte und je 11 Radien von 5 bis 15 m,
1100 Kreise; ein Gleitkörper zählt erst ab 0.5 m Tiefe – nach Vorgabe,
nicht nachgeschlagen: flachere Rutschungen an der Oberfläche schützt man
anders, und ohne Kohäsion wäre der ungünstigste Körper sonst beliebig
flach. Höchstens 30 je Richtung und 30 Radien: die Seite rechnet jeden
Kreis nach jeder Änderung neu. Vom gefundenen Kreis aus sucht es ein
ungünstigeres Gleitpolygon, bis man das abschaltet – nach Vorgabe, nicht
nachgeschlagen: in geschichtetem Boden lässt SIA 267:2013, 14.4.3.4 Kreise
allein nicht gelten. Ein Gleitkreis von Hand, der
ausschliesst, wird nicht nachgewiesen; sein Gleitkörper begrenzt die
Suche: jeder, der ganz oder zur Hälfte in ihm liegt, fällt weg (Plan vom
2026-11-27; die Hälfte nach Vorgabe, nicht nachgeschlagen – siehe
opencivil/boeschung/suche.py).


## LASTEN, WÄNDE UND ANKER

Eine Last wirkt lotrecht auf das Gelände, zwischen den x ihrer Enden, mit
q = 10 kPa und veränderlich, bis man es ändert; veränderliche zählen
γ_Q = 1.30-fach (SIA 260:2013, 4.4.3.4, Tabelle 1, Typ 3). Eine Wand geht
von ihrem Kopf, dem oberen Ende, zum Fuss; ihr Widerstand ist gerechnet,
mit M_Rd = 300 kNm/m und V_Rd = 500 kN/m, oder von Hand, R_d = 100 kN/m.
Ein Anker geht von seinem Kopf bis zum Ende seines Verankerungskörpers,
mit P_0 = 300 kN, γ_A = 1.0, R_k = 600 kN, γ_M = 1.35 – die untere
Grenze von Gl. (57) –, s = 2 m und l_v = 5 m. Die Zahlen ohne Normstelle
sind nach Vorgabe, nicht nachgeschlagen: ein Beispiel, das man ändert.


## DIE RASCHE ABSENKUNG

Ein zweiter Spiegel, auch eine Linie von Rand zu Rand: wo das Wasser nach
der Absenkung steht. Er zählt nur mit Grundwasserspiegel; wie, sagt
[[opencivil.boeschung.modell]].


## DIE UNENDLICH LANGE BÖSCHUNG

Mit `art` «unendlich» rechnet statt der Zeichnung ein Hang: α = 20°, die
Gleitfläche t = 3 m tief, ohne Wasser – und wo es hangparallel strömt, sein
Spiegel t_w = 1 m tief –, mit demselben Boden wie eine neue Schicht; nach
Vorgabe, nicht nachgeschlagen: ein Beispiel, das man ändert. Tiefen gelten
lotrecht, wie im Buch (Kap. 9.1.8). Was gezeichnet ist, bleibt und rechnet
wieder, sobald sie «beliebig» ist. Das Wasser zählt dort nur mit
hangparallelem Wasser.


## DAS ERDBEBEN

Bis man es einschaltet, rechnet die Böschung ohne Erdbeben. Dann wie die
Wand aus Mauerwerk mit Zone Z1b, Baugrundklasse C und Bauwerksklasse I,
dazu q_a = 1.5, der kleinere Wert für eine Böschung nach SIA 267:2013,
Tabelle 2, q_h = 1.5 für übliche Gleitkreise nach Tabelle 3 und ψ_2 = 0.6
für Verkehr bis 3.5 t nach SIA 260:2013, Anhang A, Tabelle 2 – die
Auswahl nach Vorgabe, nicht nachgeschlagen: ein Beispiel, das man ändert.

## Inhalt

### BoeschungsknotenEintrag

```python
@dataclass
class BoeschungsknotenEintrag(Beschreibung)
```

Ein Punkt des Schnitts, in m.

- `kennung: str = ''`
- `x: float = bereich(0.0, heisst='x', einheit=M)`
- `y: float = bereich(0.0, heisst='y', einheit=M)`

### Bodenwerte

```python
@dataclass
class Bodenwerte(Beschreibung)
```

Die Werte eines Bodens: einer Schicht, und eines Hangs – an einer Stelle, für beide.

- `gamma: float = bereich(20.0, heisst='Raumlast γ', einheit=KN_PRO_M3, ueber=0.0, bis_…` – Über dem Grundwasser, feucht.
- `gamma_g: float = bereich(21.0, heisst='Raumlast gesättigt γ_g', einheit=KN_PRO_M3, ueb…` – Unter dem Grundwasser.
- `verhalten: Verhalten = Verhalten.DRAINIERT`
- `phi_k: float = bereich(30.0, heisst="Reibungswinkel φ'_k", einheit=GRAD, ab=0.0, unt…`
- `c_k: float = bereich(0.0, heisst="Kohäsion c'_k", einheit=KPA, ab=0.0, zeichen="c'…`
- `s_u: float = bereich(50.0, heisst='Scherfestigkeit s_u,k', einheit=KPA, ab=0.0, ze…`

### BoeschungsschichtEintrag

```python
@dataclass
class BoeschungsschichtEintrag(Bodenwerte)
```

Eine Schicht: die Linie ihrer Oberkante, von Rand zu Rand, und die Werte ihres Bodens.

- `kennung: str = ''`
- `knoten: List[str] = field(default_factory=list)`

### HangEintrag

```python
@dataclass
class HangEintrag(Bodenwerte)
```

Die unendlich lange Böschung: wie steil der Hang ist, wie tief die
Gleitfläche liegt, ob und wie tief Wasser parallel zum Hang strömt, und
sein Boden – siehe Dateikopf.

- `alpha: float = bereich(20.0, heisst='Neigung α', einheit=GRAD, ueber=0.0, unter=90.0…`
- `t: float = bereich(3.0, heisst='Tiefe der Gleitfläche t', einheit=M, ueber=0.0, …` – Lotrecht unter dem Gelände.
- `grundwasser: Hangwasser = Hangwasser.OHNE`
- `t_w: float = bereich(1.0, heisst='Tiefe des Grundwasserspiegels t_w', einheit=M, a…` – Lotrecht unter dem Gelände – nur mit hangparallelem Wasser gebraucht.

### GrundwasserEintrag

```python
@dataclass
class GrundwasserEintrag(Beschreibung)
```

Der Grundwasserspiegel: eine Linie von Rand zu Rand.

- `kennung: str = ''`
- `knoten: List[str] = field(default_factory=list)`

### AbsenkungEintrag

```python
@dataclass
class AbsenkungEintrag(Beschreibung)
```

Der Spiegel nach einer raschen Absenkung: eine Linie von Rand zu Rand.

- `kennung: str = ''`
- `knoten: List[str] = field(default_factory=list)`

### GleitkreisEintrag

```python
@dataclass
class GleitkreisEintrag(Beschreibung)
```

Ein Gleitkreis von Hand: sein Mittelpunkt, ein Knoten, und sein Radius
– nachgewiesen oder, mit `ausschliessen`, eine Grenze der Suche.

- `kennung: str = ''`
- `knoten: str = ''`
- `r: float = bereich(10.0, heisst='Radius r', einheit=M, ueber=0.0, zeichen='r')`
- `ausschliessen: bool = False` – Ob sein Gleitkörper aus der Suche fällt, samt jedem, der zur Hälfte oder mehr in ihm liegt.

### GleitpolygonEintrag

```python
@dataclass
class GleitpolygonEintrag(Beschreibung)
```

Ein Gleitpolygon von Hand: eine Gleitfläche als Polygonzug von Knoten,
etwa längs einer weichen Schicht – gerechnet nach Janbu.

- `kennung: str = ''`
- `knoten: List[str] = field(default_factory=list)`

### SuchrasterEintrag

```python
@dataclass
class SuchrasterEintrag(Beschreibung)
```

Ein Suchraster: sein Viereck, ein Zug von vier Knoten, die Zahl seiner
Mittelpunkte je Richtung und der Bereich seiner Radien – siehe Dateikopf.

- `kennung: str = ''`
- `knoten: List[str] = field(default_factory=list)`
- `n_x: int = bereich(10, heisst='Mittelpunkte in x', ab=1, bis=HOECHSTENS, zeichen…`
- `n_y: int = bereich(10, heisst='Mittelpunkte in y', ab=1, bis=HOECHSTENS, zeichen…`
- `r_min: float = bereich(5.0, heisst='Kleinster Radius r_min', einheit=M, ueber=0.0, b…`
- `r_max: float = bereich(15.0, heisst='Grösster Radius r_max', einheit=M, ueber=0.0, z…`
- `n_r: int = bereich(11, heisst='Radien je Mittelpunkt', ab=1, bis=HOECHSTENS, zei…`
- `t_min: float = bereich(0.5, heisst='Kleinste Tiefe eines Gleitkörpers t_min', einhei…`
- `suchen: bool = True` – Ob die Suche vom ungünstigsten Kreis des Rasters aus Mittelpunkt und Radius verschiebt.
- `polygon: bool = True` – Ob vom gefundenen Kreis aus ein ungünstigeres Gleitpolygon gesucht wird, nach Janbu.

### BoeschungslastEintrag

```python
@dataclass
class BoeschungslastEintrag(Beschreibung)
```

Eine Last auf dem Gelände, von Knoten zu Knoten: sie wirkt lotrecht zwischen den x der beiden.

- `kennung: str = ''`
- `von: str = ''`
- `bis: str = ''`
- `q: float = bereich(10.0, heisst='Last q', einheit=KPA, ab=0.0, zeichen='q')`
- `art: Lastart = Lastart.VERAENDERLICH`

### BoeschungswandEintrag

```python
@dataclass
class BoeschungswandEintrag(Beschreibung)
```

Eine Wand, etwa ein Baugrubenabschluss, von Knoten zu Knoten – welcher
oben liegt, ist ihr Kopf. Ihr Widerstand gerechnet, aus M_Rd und V_Rd,
oder von Hand, R_d.

- `kennung: str = ''`
- `von: str = ''`
- `bis: str = ''`
- `widerstand: Wandwiderstand = Wandwiderstand.GERECHNET`
- `M_Rd: float = bereich(300.0, heisst='Biegewiderstand M_Rd', einheit=KNM_PRO_M, ab=0…`
- `V_Rd: float = bereich(500.0, heisst='Querkraftwiderstand V_Rd', einheit=KN_PRO_M, a…`
- `R_d: float = bereich(100.0, heisst='Widerstand R_d', einheit=KN_PRO_M, ab=0.0, zei…`

### BoeschungsankerEintrag

```python
@dataclass
class BoeschungsankerEintrag(Beschreibung)
```

Ein vorgespannter Anker, von seinem Kopf (`von`) bis zum Ende seines
Verankerungskörpers (`bis`) – im Schnitt eine Reihe, s auseinander.

- `kennung: str = ''`
- `von: str = ''`
- `bis: str = ''`
- `P_0: float = bereich(300.0, heisst='Festsetzkraft P_0', einheit=KN, ab=0.0, zeiche…`
- `gamma_A: float = bereich(1.0, heisst='Ankerkraftbeiwert γ_A', ueber=0.0, zeichen='γ_A')`
- `R_k: float = bereich(600.0, heisst='Tragwiderstand R_k', einheit=KN, ab=0.0, zeich…`
- `gamma_M: float = bereich(1.35, heisst='Widerstandsbeiwert γ_M', ab=1.35, zeichen='γ_M')` – Nie unter 1.35: Gl. (57).
- `abstand: float = bereich(2.0, heisst='Abstand der Anker s', einheit=M, ueber=0.0, zeic…`
- `l_v: float = bereich(5.0, heisst='Länge des Verankerungskörpers l_v', einheit=M, u…`

### BoeschungEintrag

```python
@dataclass
class BoeschungEintrag(ZeichnungInDerEbene, BauteilEintrag)
```

Eine Böschung im Schnitt. Ohne Regeln, die das ganze Projekt aufhielten:
was ihrer Zeichnung fehlt, steht in ihren Meldungen, und die anderen
Bauteile rechnen weiter.

- `BEZEICHNUNG = 'Böschung'`
- `STAMM = 'Böschung'`
- `ERSTE_MATERIALIEN = {'wasser': 'fluessigkeit'}`
- `KNOTEN = BoeschungsknotenEintrag`
- `VORSILBEN = VORSILBEN`
- `kennung: str`
- `name: str`
- `art: Boeschungsart = Boeschungsart.BELIEBIG` – Gezeichnet oder unendlich lang – was die andere Art braucht, bleibt und wartet.
- `knoten: List[BoeschungsknotenEintrag] = field(default_factory=list)`
- `schichten: List[BoeschungsschichtEintrag] = field(default_factory=list)`
- `grundwasser: List[GrundwasserEintrag] = field(default_factory=list)`
- `absenkung: List[AbsenkungEintrag] = field(default_factory=list)`
- `gleitkreise: List[GleitkreisEintrag] = field(default_factory=list)`
- `polygone: List[GleitpolygonEintrag] = field(default_factory=list)`
- `raster: List[SuchrasterEintrag] = field(default_factory=list)`
- `lasten: List[BoeschungslastEintrag] = field(default_factory=list)`
- `waende: List[BoeschungswandEintrag] = field(default_factory=list)`
- `anker: List[BoeschungsankerEintrag] = field(default_factory=list)`
- `hang: HangEintrag = teil(HangEintrag, heisst='Hang')` – Die unendlich lange Böschung – nur mit `art` «unendlich» gerechnet.
- `verfahren: Lamellenverfahren = einer_von(KREISVERFAHREN, Lamellenverfahren.BISHOP)` – Wie ein Gleitkreis gerechnet wird – ein Gleitpolygon nach Janbu.
- `gamma_phi: float = bereich(1.2, heisst='Partialfaktor γ_φ', ueber=0.0)`
- `gamma_c: float = bereich(1.5, heisst='Partialfaktor γ_c', ueber=0.0)`
- `gamma_cu: float = bereich(1.5, heisst='Partialfaktor γ_cu', ueber=0.0)`
- `gamma_Q: float = bereich(1.3, heisst='Lastbeiwert γ_Q', ueber=0.0)`
- `gamma_R: float = bereich(1.0, heisst='Widerstandsbeiwert γ_R', ab=1.0)` – Nie unter 1.0: Gl. (20) nennt 1.0 bis 1.2.
- `wasser: str = materialfeld('fluessigkeit')` – Die Kennung des Grundwassers, einer Flüssigkeit – nur mit Grundwasserspiegel gebraucht, als unendlich lange Böschung nur mit hangparallelem Wasser ([[opencivil.projekt.boeschung#BoeschungEintrag.mit_wasser|mit_wasser]]).
- `erdbeben: Erdbeben = Erdbeben.OHNE`
- `zone: Erdbebenzone = Erdbebenzone.Z1B`
- `baugrund: Baugrundklasse = Baugrundklasse.C`
- `bauwerksklasse: Bauwerksklasse = Bauwerksklasse.I`
- `q_a: Verhaltensbeiwert = Verhaltensbeiwert.Q_15`
- `q_h: float = bereich(1.5, heisst='Beiwert q_h', ab=1.0)` – Nie unter 1.0: Tabelle 3 beginnt dort.
- `psi_2: float = bereich(0.6, heisst='Beiwert ψ_2', ab=0.0, bis=1.0)`
- `beschreibung: str = ''` – Freier Text – geht in keine Rechnung ein.

#### BoeschungEintrag.lagen

```python
def lagen(self) -> dict
```

Kennung -> `(x, y)` jedes Knotens, in m.

#### BoeschungEintrag.mit_wasser

```python
@property
def mit_wasser(self) -> bool
```

Ob sie Wasser braucht: gezeichnet mit Grundwasserspiegel, unendlich lang mit hangparallelem Wasser.

#### BoeschungEintrag.materialien

```python
def materialien(self) -> List[str]
```

Das Wasser nur, wo es wirkt: gezeichnet mit Grundwasserspiegel, als
unendlich lange Böschung mit hangparallelem Wasser ([[opencivil.projekt.boeschung#BoeschungEintrag.mit_wasser|mit_wasser]]).

#### BoeschungEintrag.unendlich_lang

```python
def unendlich_lang(self, **felder: Any) -> HangEintrag
```

Die Böschung als unendlich langer Hang – als Stichwort `alpha` in
Grad, `t` und `t_w` in m, `grundwasser`, ohne oder
hangparallel, und die Werte seines Bodens wie bei [[opencivil.projekt.boeschung#BoeschungEintrag.schicht|schicht]].
Was gezeichnet ist, bleibt; es rechnet wieder mit `art` «beliebig».

#### BoeschungEintrag.schicht

```python
def schicht(self, punkte: Sequence[Ort], **felder: Any) -> BoeschungsschichtEintrag
```

Eine Schicht, deren Oberkante durch diese Punkte geht – die Werte
ihres Bodens als Stichwort: `gamma` und `gamma_g` in kN/m³,
`verhalten`, `phi_k` in Grad, `c_k` und `s_u` in kPa.

#### BoeschungEintrag.grundwasserspiegel

```python
def grundwasserspiegel(self, punkte: Sequence[Ort]) -> GrundwasserEintrag
```

Der Grundwasserspiegel durch diese Punkte.

#### BoeschungEintrag.absenkungsspiegel

```python
def absenkungsspiegel(self, punkte: Sequence[Ort]) -> AbsenkungEintrag
```

Der Spiegel nach einer raschen Absenkung durch diese Punkte.

#### BoeschungEintrag.gleitkreis

```python
def gleitkreis(self, mitte: Ort, r: float, ausschliessen: bool=False) -> GleitkreisEintrag
```

Ein Gleitkreis um diesen Mittelpunkt mit dem Radius `r` in m – mit
`ausschliessen` keiner, der nachgewiesen wird, sondern eine Grenze
der Suche.

#### BoeschungEintrag.gleitpolygon

```python
def gleitpolygon(self, punkte: Sequence[Ort]) -> GleitpolygonEintrag
```

Ein Gleitpolygon durch diese Punkte, von einem Ende zum anderen.

#### BoeschungEintrag.suchraster

```python
def suchraster(self, ecken: Sequence[Ort], **felder: Any) -> SuchrasterEintrag
```

Ein Suchraster im Viereck dieser Ecken, der Reihe nach – zwei Orte
`(x, y)` genügen für ein Rechteck aus zwei gegenüberliegenden
Ecken. Die Felder als Stichwort: `n_x`, `n_y`, `r_min` und
`r_max` in m, `n_r`, `t_min` in m, `suchen`, `polygon`.

#### BoeschungEintrag.last

```python
def last(self, von: Ort, bis: Ort, **felder: Any) -> BoeschungslastEintrag
```

Eine Last auf dem Gelände zwischen den x dieser Orte – als
Stichwort `q` in kPa und `art`, ständig oder veränderlich.

#### BoeschungEintrag.wand

```python
def wand(self, kopf: Ort, fuss: Ort, **felder: Any) -> BoeschungswandEintrag
```

Eine Wand von `kopf` zu `fuss` – als Stichwort `widerstand`,
gerechnet oder von Hand, `M_Rd` in kNm/m, `V_Rd` und `R_d` in kN/m.

#### BoeschungEintrag.vorgespannter_anker

```python
def vorgespannter_anker(self, kopf: Ort, ende: Ort, **felder: Any) -> BoeschungsankerEintrag
```

Ein Anker von `kopf` bis `ende`, dem Ende seines
Verankerungskörpers – als Stichwort `P_0` und `R_k` in kN,
`gamma_A`, `gamma_M`, `abstand` und `l_v` in m.


## Konstanten

- `VORSILBEN = {'schichten': 'S', 'grundwasser': 'W', 'absenkung': 'AS', 'gleitkreis…` – Womit die Kennungen der Teile einer Böschung beginnen.
- `HOECHSTENS = 30` – Wie viele Mittelpunkte je Richtung und Radien ein Suchraster höchstens hat – siehe Dateikopf.

## Braucht

- [[opencivil.boeschung.erdbeben]]
- [[opencivil.boeschung.modell]]
- [[opencivil.boeschung.unendlich]]
- [[opencivil.boeschung.verfahren]]
- [[opencivil.core.einheiten]]
- [[opencivil.erdbeben.ersatzkraft]]
- [[opencivil.geotechnik.verhalten]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.lesen]]
- [[opencivil.projekt.netz]]

## Gebraucht von

- [[opencivil.projekt]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.boeschung]]
- [[opencivil.projekt.projekt]]
- [[opencivil.web.api]]
- [[opencivil.web.boeschungsdaten]]
