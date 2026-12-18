---
erzeugt: 6cc5217b966e
art: modul
tags: [modul]
---
> [!abstract] opencivil/boeschung/modell.py
> eine Böschung im Schnitt: ihre Schichten und ihr Grundwasser.
> Paket [[opencivil.boeschung]] · [Quelltext](../../opencivil/boeschung/modell.py)

## VERANTWORTUNG

Die Böschung, wie sie gezeichnet ist ([[opencivil.boeschung.modell#Boeschung|Boeschung]]): ihre Schichten,
je mit der Linie ihrer Oberkante und ihrem Boden ([[opencivil.boeschung.modell#Schicht|Schicht]],
[[opencivil.boeschung.modell#Boden|Boden]]), ihr Grundwasserspiegel, auch eine Linie ([[opencivil.boeschung.modell#Linie|Linie]]),
der Spiegel nach einer raschen Absenkung, die Gleitkreise von Hand ([[opencivil.boeschung.modell#Gleitkreis|Gleitkreis]]), die Gleitpolygone von Hand
– Gleitflächen als Polygonzug, wieder Linien –, die Raster, in denen die
Suche beginnt ([[opencivil.boeschung.modell#Suchraster|Suchraster]]), die Kreise, deren Gleitkörper sie
ausschliesst, die Lasten auf dem Gelände ([[opencivil.boeschung.modell#Last|Last]]), die Wände
([[opencivil.boeschung.modell#Wand|Wand]]) und die Anker ([[opencivil.boeschung.modell#Anker|Anker]]). Daraus, was jede
Rechnung an ihr braucht: das Gelände, auch als Linienzug, die Säule der
Schichten über einem Punkt, die Schicht an einem Punkt, die Stellen, an
denen eine Linie knickt, zwei sich kreuzen oder eine Last beginnt oder
endet – und die Flächen, mit denen das Bild die Schichten füllt.


## DIE SCHICHTEN

Jede Schicht ist eine Linie über die ganze Breite des Schnitts, ihre
Oberkante. Sie reicht von ihrer Linie hinunter bis zur nächsten Linie
darunter, die unterste ohne Ende. Das Gelände ist, was von allen Linien am
höchsten liegt. Eine Reihenfolge der Schichten braucht es so nicht, und
eine Linie darf eine andere kreuzen: wo sie über ihr liegt, liegt auch ihre
Schicht darüber – so keilt eine Schicht aus.

Eine Linie geht von einem Rand zum anderen, von links oder von rechts
gezeichnet. Senkrecht springen darf sie – an einer Wand, einer Stufe –,
zurück laufen nicht: einen Überhang rechnet das Werkzeug nicht
([[opencivil.boeschung.pruefen|pruefen]]).


## DIE RASCHE ABSENKUNG

Sinkt das Wasser vor einer Böschung rasch, etwa in einem Stausee, bleibt
der Boden gesättigt, und sein Porenwasser fliesst nicht so schnell ab. Der
Spiegel bleibt darum im Hang, wo er vor der Absenkung war, und sinkt nur
dort, wo zuvor Wasser über dem Gelände stand: bis auf das Gelände, oder
bis auf den Spiegel nach der Absenkung, wo dieser noch darüber liegt. So
fällt mit dem Wasser über dem Gelände auch der Porenwasserdruck darunter um
sein Gewicht ([[opencivil.boeschung.modell#Boeschung.wasserspiegel|Boeschung.wasserspiegel]]) – nach Vorgabe, nicht
nachgeschlagen: das Buch nennt die rasche Absenkung als Ursache eines
Porenwasserüberdrucks (Kap. 9.1.4), ohne zu sagen, wie man ihn rechnet; so
gerechnet, liegt er auf der sicheren Seite. Gerechnet wird nur der Zustand
nach der Absenkung; den davor rechnet dieselbe Böschung ohne sie.


## LASTEN, WÄNDE UND ANKER

Eine Last liegt lotrecht und gleichmässig auf dem Gelände, zwischen den x
ihrer Enden, wo immer sie gezeichnet sind – ständig oder veränderlich.
Eine Wand und ein Anker sind Strecken: die Wand von ihrem Kopf, dem oberen
Ende, zu ihrem Fuss; der Anker von seinem Kopf bis zum Ende seines
Verankerungskörpers. Was sie einem Gleitkörper entgegenhalten, rechnet
[[opencivil.boeschung.halt|halt]]. Was eine Wand wiegt, zählt wie der Boden,
den sie verdrängt – nach Vorgabe, nicht nachgeschlagen.


## KOORDINATEN UND EINHEITEN

x nach rechts, y nach oben, in m. Raumlasten in kN/m³, Kohäsion und
Scherfestigkeit in kPa, der Reibungswinkel in Grad – die Einheiten der
Geotechnik; mit ihnen rechnet auch die Suche, ohne Umweg über Grössen.

## Inhalt

### Boden

```python
@dataclass(frozen=True)
class Boden
```

Was eine Schicht wiegt und trägt – welche Werte gelten, sagt ihr [[opencivil.boeschung.modell#Boden|verhalten]].

- `gamma: float` – Raumlast über dem Grundwasser, feucht, in kN/m³.
- `gamma_g: float` – Raumlast unter dem Grundwasser, gesättigt, in kN/m³ (Kap. 1.4 des Buches).
- `verhalten: Verhalten = Verhalten.DRAINIERT`
- `phi_k: float = 0.0` – Reibungswinkel, charakteristisch, in Grad – drainiert.
- `c_k: float = 0.0` – Kohäsion, charakteristisch, in kPa – drainiert.
- `s_u: float = 0.0` – Undrainierte Scherfestigkeit, charakteristisch, in kPa – undrainiert.
- `name: str = ''` – Der Name des Bodens, eines Materials – für die Tabelle der Herleitung und die Meldungen. Seit 2026-12-18; bis dahin hatte jede Schicht ihre Zahlen selbst.

### Linie

```python
@dataclass(frozen=True)
class Linie
```

Eine Linie des Schnitts, wie gezeichnet: Oberkante einer Schicht, Grundwasserspiegel, Gleitpolygon.

- `name: str`
- `punkte: Tuple[Punkt, ...]`

#### Linie.geordnet

```python
@cached_property
def geordnet(self) -> Tuple[Punkt, ...]
```

Die Punkte von links nach rechts – umgekehrt, wenn sie von rechts gezeichnet ist.

#### Linie.x0

```python
@property
def x0(self) -> float
```

#### Linie.x1

```python
@property
def x1(self) -> float
```

#### Linie.ruecklauf

```python
def ruecklauf(self) -> Optional[Punkt]
```

Der Punkt, an dem die Linie zurück zu laufen beginnt – None, wenn nirgends.

#### Linie.hoehe

```python
def hoehe(self, x: float, rechts: bool=False) -> Optional[float]
```

Wo die Linie bei `x` liegt, in m – None neben ihr. An einem
senkrechten Sprung gilt die Seite links von ihm, mit `rechts` die
rechts von ihm. Gilt nur für eine Linie, die nicht zurück läuft.

### Schicht

```python
@dataclass(frozen=True)
class Schicht
```

Eine Schicht: die Linie ihrer Oberkante, die ihr den Namen gibt, und ihr Boden.

- `linie: Linie`
- `boden: Boden`

#### Schicht.name

```python
@property
def name(self) -> str
```

### Gleitkreis

```python
@dataclass(frozen=True)
class Gleitkreis
```

Ein Gleitkreis: sein Mittelpunkt und sein Radius, in m.

- `name: str`
- `mitte: Punkt`
- `r: float`

#### Gleitkreis.hoehe

```python
def hoehe(self, x: float) -> float
```

Wo seine Gleitfläche, der untere Halbkreis, bei `x` liegt, in m.

### Suchraster

```python
@dataclass(frozen=True)
class Suchraster
```

Ein Raster von Mittelpunkten mit einem Bereich von Radien: wo die Suche
nach dem ungünstigsten Gleitkreis beginnt ([[opencivil.boeschung.suche|suche]]).
Gezeichnet als Viereck, meist ein Rechteck; die Mittelpunkte teilen es
gleichmässig, die Ecken mitgezählt – ist nur einer verlangt, liegt er in
der Mitte, ebenso ein einziger Radius.

- `name: str`
- `ecken: Tuple[Punkt, ...]` – Die Ecken des Vierecks, der Reihe nach – vier, sonst meldet die Prüfung.
- `n_x: int` – Wie viele Mittelpunkte längs der Seiten, die waagrechter liegen.
- `n_y: int` – Wie viele längs der anderen beiden.
- `r_min: float`
- `r_max: float` – Der Bereich der Radien, in m.
- `n_r: int` – Wie viele Radien je Mittelpunkt, r_min und r_max mitgezählt.
- `t_min: float = 0.0` – Wie tief ein Gleitkörper mindestens reicht, damit er in der Suche zählt, in m.
- `suchen: bool = True` – Ob die Suche vom ungünstigsten Kreis des Rasters aus weitergeht.
- `polygon: bool = True` – Ob vom gefundenen Kreis aus ein ungünstigeres Gleitpolygon gesucht wird.

#### Suchraster.polygonfall

```python
@property
def polygonfall(self) -> str
```

Wie das Gleitpolygon heisst, das seine Suche findet – im Nachweis ein eigener Fall.

#### Suchraster.mittelpunkte

```python
def mittelpunkte(self) -> List[List[Punkt]]
```

Die Mittelpunkte, Reihe um Reihe: `[j][i]`, i längs der Seiten, die
waagrechter liegen – bilinear zwischen den Ecken, so dass auch ein
schiefes Viereck sein Raster hat.

#### Suchraster.radien

```python
def radien(self) -> List[float]
```

Die Radien je Mittelpunkt, aufsteigend, in m.

### _teilung

```python
def _teilung(n: int) -> List[float]
```

n Stellen von 0 bis 1, beide Enden mitgezählt – eine allein in der Mitte.

### _steiler

```python
def _steiler(u: Punkt, v: Punkt) -> bool
```

Ob die Richtung u steiler liegt als v.

### _bilinear

```python
def _bilinear(a: Punkt, b: Punkt, c: Punkt, d: Punkt, s: float, t: float) -> Punkt
```

Der Punkt bei (s, t) im Viereck a, b, c, d: s von a nach b, t von a nach d.

### Flaeche

```python
@dataclass(frozen=True)
class Flaeche
```

Ein Stück einer Schicht im Bild: ein Viereck in einem Streifen des Schnitts.

- `schicht: str`
- `ecken: Tuple[Punkt, ...]`

### Boeschungsart

```python
class Boeschungsart(Wahl)
```

Wie eine Böschung beschrieben ist: gezeichnet, im Schnitt mit allem, was
dazugehört, oder als unendlich lange Böschung, ein Hang aus einer Neigung
und einer Tiefe ([[opencivil.boeschung.unendlich|unendlich]]).

- `BELIEBIG = 'beliebig'`
- `UNENDLICH = 'unendlich'`

#### Boeschungsart.beschriftung

```python
@property
def beschriftung(self) -> str
```

#### Boeschungsart.erklaerung

```python
@property
def erklaerung(self) -> str
```

### Lastart

```python
class Lastart(Wahl)
```

Wie lange eine Last auf dem Gelände liegt – und so, wie sie zählt.

- `STAENDIG = 'staendig'`
- `VERAENDERLICH = 'veraenderlich'`

#### Lastart.beschriftung

```python
@property
def beschriftung(self) -> str
```

#### Lastart.erklaerung

```python
@property
def erklaerung(self) -> str
```

### Last

```python
@dataclass(frozen=True)
class Last
```

Eine Last auf dem Gelände: lotrecht, gleichmässig von x0 bis x1, je m² Grundriss.

- `name: str`
- `x0: float`
- `x1: float`
- `q: float` – In kPa.
- `art: Lastart = Lastart.VERAENDERLICH`

#### Last.veraenderlich

```python
@property
def veraenderlich(self) -> bool
```

#### Last.auf

```python
def auf(self, a: float, b: float) -> float
```

Was von ihr auf dem Stück des Geländes von `a` bis `b` liegt, in kN/m.

### Wandwiderstand

```python
class Wandwiderstand(Wahl)
```

Woher der Widerstand einer Wand gegen einen Gleitkörper kommt.

- `GERECHNET = 'gerechnet'`
- `VON_HAND = 'von_hand'`

#### Wandwiderstand.beschriftung

```python
@property
def beschriftung(self) -> str
```

#### Wandwiderstand.erklaerung

```python
@property
def erklaerung(self) -> str
```

### Wand

```python
@dataclass(frozen=True)
class Wand
```

Eine Wand, etwa ein Baugrubenabschluss: eine Strecke von ihrem Kopf, dem
oberen Ende, zu ihrem Fuss – je Meter gerechnet.

- `name: str`
- `kopf: Punkt`
- `fuss: Punkt`
- `widerstand: Wandwiderstand = Wandwiderstand.GERECHNET`
- `M_Rd: float = 0.0` – Ihr Biegewiderstand, in kNm/m – gerechnet.
- `V_Rd: float = 0.0` – Ihr Querkraftwiderstand, in kN/m – gerechnet.
- `R_d: float = 0.0` – Was sie hält, in kN/m – von Hand.

#### Wand.laenge

```python
@property
def laenge(self) -> float
```

Wie lang sie ist, vom Kopf bis zum Fuss, in m.

### Anker

```python
@dataclass(frozen=True)
class Anker
```

Ein vorgespannter Anker: eine Strecke von seinem Kopf bis zum Ende seines
Verankerungskörpers, so gezeichnet – dieser ist ihr letztes Stück, l_v lang.

- `name: str`
- `kopf: Punkt`
- `ende: Punkt`
- `P_0: float` – Die Festsetzkraft, in kN.
- `gamma_A: float` – Der Ankerkraftbeiwert.
- `R_k: float` – Sein Tragwiderstand, charakteristisch, in kN – der kleinere von innerem und äusserem.
- `gamma_M: float`
- `abstand: float` – Wie weit die Anker einer Reihe auseinander liegen, quer zum Schnitt, in m.
- `l_v: float` – Die Länge seines Verankerungskörpers, in m.

#### Anker.laenge

```python
@property
def laenge(self) -> float
```

Wie lang er ist, vom Kopf bis zum Ende, in m.

#### Anker.ueberlastet

```python
@property
def ueberlastet(self) -> bool
```

Ob γ_A · P_0 mehr ist als R_k / γ_M – Gl. (60) verlangt es nicht mehr.

#### Anker.R_d

```python
@property
def R_d(self) -> float
```

Was er hält, in kN: γ_A · P_0, höchstens R_k / γ_M – siehe [[opencivil.boeschung.halt|halt]].

#### Anker.je_meter

```python
@property
def je_meter(self) -> float
```

Was er hält, je Meter Böschung, in kN/m.

### Boeschung

```python
@dataclass(frozen=True)
class Boeschung
```

Die Böschung im Schnitt: ihre Schichten und ihr Grundwasser, wie gezeichnet.

- `schichten: Tuple[Schicht, ...] = ()`
- `grundwasser: Tuple[Linie, ...] = ()` – Der Grundwasserspiegel – einer, oder keiner; mehr meldet die Prüfung.
- `gleitkreise: Tuple[Gleitkreis, ...] = ()` – Die Gleitkreise von Hand, die nachgewiesen werden.
- `raster: Tuple[Suchraster, ...] = ()`
- `ausschluesse: Tuple[Gleitkreis, ...] = ()` – Die Kreise, deren Gleitkörper die Suche ausschliesst: jeder Gleitkörper, der zur Hälfte oder mehr in einem von ihnen liegt, fällt weg.
- `polygone: Tuple[Linie, ...] = ()` – Die Gleitpolygone von Hand, die nachgewiesen werden: Gleitflächen als Polygonzug.
- `lasten: Tuple[Last, ...] = ()`
- `waende: Tuple[Wand, ...] = ()`
- `anker: Tuple[Anker, ...] = ()`
- `absenkung: Tuple[Linie, ...] = ()` – Der Spiegel nach einer raschen Absenkung – einer, oder keiner; nur mit Grundwasserspiegel.

#### Boeschung.mit_kreisen

```python
@property
def mit_kreisen(self) -> bool
```

Ob ein Kreis nachgewiesen wird: von Hand oder von einem Suchraster gefunden.

#### Boeschung.mit_polygonen

```python
@property
def mit_polygonen(self) -> bool
```

Ob ein Gleitpolygon nachgewiesen wird: von Hand oder von einem Suchraster gefunden.

#### Boeschung.mit_veraenderlichen

```python
@property
def mit_veraenderlichen(self) -> bool
```

Ob eine veränderliche Last auf dem Gelände liegt: dann rechnet jeder Gleitkörper auch ohne sie.

#### Boeschung.breite

```python
@property
def breite(self) -> Optional[Tuple[float, float]]
```

Von wo bis wo der Schnitt reicht, in m: so weit wie die Schichten – None ohne.

#### Boeschung.hoehen

```python
def hoehen(self, x: float, rechts: bool=False) -> List[Tuple[float, Schicht]]
```

Wo die Linien der Schichten bei `x` liegen, von oben nach unten, je mit Schicht.

#### Boeschung.gelaende

```python
def gelaende(self, x: float, rechts: bool=False) -> Optional[float]
```

Wo das Gelände bei `x` liegt: die höchste Linie dort – None neben dem Schnitt.

#### Boeschung.wasserspiegel

```python
def wasserspiegel(self, x: float) -> Optional[float]
```

Wo das Grundwasser bei `x` steht, wie es zählt, in m – None ohne
Grundwasserspiegel. Nach einer raschen Absenkung bleibt es, wo es
war, ausser wo es über dem Gelände stand: dort sinkt es bis auf das
Gelände, höchstens bis auf den Spiegel nach der Absenkung – siehe
Dateikopf.

#### Boeschung.gelaendelinie

```python
@cached_property
def gelaendelinie(self) -> Tuple[Punkt, ...]
```

Das Gelände als Linienzug von Rand zu Rand: ein Punkt an jeder Stelle,
an der eine Linie knickt oder zwei sich kreuzen, zwei übereinander, wo
es senkrecht springt. Leer ohne Schicht.

#### Boeschung.stellen

```python
@cached_property
def stellen(self) -> Tuple[float, ...]
```

Wo eine Linie knickt oder zwei sich kreuzen, Schichten, Grundwasser
und Absenkung, und wo eine Last beginnt oder endet: x jeder solchen
Stelle, in m, aufsteigend – zwischen zwei von ihnen ist jede Linie
gerade, auch der Spiegel, wie er zählt, und die Last gleich.

#### Boeschung.schicht_bei

```python
def schicht_bei(self, x: float, y: float) -> Optional[Schicht]
```

Die Schicht am Punkt (x, y): die der nächsten Linie darüber – None über dem Gelände.

#### Boeschung.saeule

```python
def saeule(self, x: float, unten: float, rechts: bool=False) -> List[Tuple[Schicht, float, float]]
```

Die Schichten über dem Punkt (x, unten), vom Gelände hinab: je
Schicht, von welcher Höhe bis zu welcher sie dort reicht, in m. Leer,
wenn der Punkt über dem Gelände liegt.

#### Boeschung.flaechen

```python
def flaechen(self, unten: float) -> List[Flaeche]
```

Die Flächen der Schichten für das Bild, bis `unten` hinab: der
Schnitt in Streifen zwischen allen Knicken und Kreuzungen der Linien,
in jedem je Schicht ein Viereck von ihrer Linie bis zur nächsten
darunter – so wie [[opencivil.boeschung.modell#Boeschung.schicht_bei|schicht_bei]] sie sieht.

### kreuzungen

```python
def kreuzungen(linien: Sequence[Linie], mit: Optional[Linie]=None) -> Iterator[float]
```

Wo sich zwei der Linien kreuzen: x jeder Kreuzung, in m – mit `mit`
nur, wo diese eine Linie eine von ihnen kreuzt.

### _kreuzung

```python
def _kreuzung(a: Punkt, b: Punkt, c: Punkt, d: Punkt) -> Optional[float]
```

x des Punktes, in dem sich die Strecken a–b und c–d kreuzen – None,
wenn nicht ([[opencivil.core.ebene#kreuzung|ebene.kreuzung]]).


## Konstanten

- `TOLERANZ = 0.0001` – Wie nah zwei Lagen sein müssen, um gleich zu gelten – in m, ein Zehntel Millimeter.
- `WERTE = {v: ('gamma', 'gamma_g', *v.festigkeiten) for v in Verhalten}` – Welche Werte eines Bodens gelten, je Verhalten – für Maske, Prüfung und Herleitung: die Raumlasten und, womit er so trägt ([[opencivil.geotechnik.verhalten#Verhalten.festigkeiten|Verhalten.festigkeiten]]).
- `WANDWERTE = {Wandwiderstand.GERECHNET: ('M_Rd', 'V_Rd'), Wandwiderstand.VON_HAND:…` – Welche Werte einer Wand gelten, je Widerstand – für Maske und Herleitung.

## Braucht

- [[opencivil.core.ebene]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.geotechnik.verhalten]]

## Gebraucht von

- [[opencivil.boeschung.erdbeben]]
- [[opencivil.boeschung.halt]]
- [[opencivil.boeschung.herleitung]]
- [[opencivil.boeschung.lamellen]]
- [[opencivil.boeschung.nachweis]]
- [[opencivil.boeschung.polygonsuche]]
- [[opencivil.boeschung.pruefen]]
- [[opencivil.boeschung.rechner]]
- [[opencivil.boeschung.suche]]
- [[opencivil.boeschung.unendlich]]
- [[opencivil.boeschung.verfahren]]
- [[opencivil.boeschung.werk]]
- [[opencivil.projekt.aufbau.boeschung]]
- [[opencivil.projekt.boeschung]]
- [[opencivil.web.boeschungsdaten]]
