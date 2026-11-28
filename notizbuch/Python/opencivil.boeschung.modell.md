---
erzeugt: ff4e7432c30a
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
und die Gleitkreise von Hand ([[opencivil.boeschung.modell#Gleitkreis|Gleitkreis]]). Daraus, was jede
Rechnung an ihr braucht: das Gelände, auch als Linienzug, die Säule der
Schichten über einem Punkt, die Schicht an einem Punkt, die Stellen, an
denen eine Linie knickt oder zwei sich kreuzen – und die Flächen, mit
denen das Bild die Schichten füllt.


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

### Linie

```python
@dataclass(frozen=True)
class Linie
```

Eine Linie des Schnitts, wie gezeichnet: Oberkante einer Schicht, Grundwasserspiegel.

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

Ein Gleitkreis von Hand: sein Mittelpunkt und sein Radius, in m.

- `name: str`
- `mitte: Punkt`
- `r: float`

### Flaeche

```python
@dataclass(frozen=True)
class Flaeche
```

Ein Stück einer Schicht im Bild: ein Viereck in einem Streifen des Schnitts.

- `schicht: str`
- `ecken: Tuple[Punkt, ...]`

### Boeschung

```python
@dataclass(frozen=True)
class Boeschung
```

Die Böschung im Schnitt: ihre Schichten und ihr Grundwasser, wie gezeichnet.

- `schichten: Tuple[Schicht, ...] = ()`
- `grundwasser: Tuple[Linie, ...] = ()` – Der Grundwasserspiegel – einer, oder keiner; mehr meldet die Prüfung.
- `gleitkreise: Tuple[Gleitkreis, ...] = ()`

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

Wo der Grundwasserspiegel bei `x` liegt, in m – None ohne ihn.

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

Wo eine Linie knickt oder zwei sich kreuzen, Schichten und
Grundwasser: x jeder solchen Stelle, in m, aufsteigend – zwischen
zwei von ihnen ist jede Linie gerade.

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

### _kreuzungen

```python
def _kreuzungen(linien: Sequence[Linie]) -> Iterator[float]
```

Wo sich zwei der Linien kreuzen: x jeder Kreuzung, in m.

### _kreuzung

```python
def _kreuzung(a: Punkt, b: Punkt, c: Punkt, d: Punkt) -> Optional[float]
```

x des Punktes, in dem sich die Strecken a–b und c–d kreuzen – None, wenn nicht.


## Konstanten

- `Punkt = Tuple[float, float]` – Ein Punkt des Schnitts, `(x, y)` in m.
- `TOLERANZ = 0.0001` – Wie nah zwei Lagen sein müssen, um gleich zu gelten – in m, ein Zehntel Millimeter.
- `WERTE = {Verhalten.DRAINIERT: ('gamma', 'gamma_g', 'phi_k', 'c_k'), Verhalten…` – Welche Werte eines Bodens gelten, je Verhalten – für Maske, Prüfung und Herleitung.

## Braucht

- [[opencivil.geotechnik.verhalten]]

## Gebraucht von

- [[opencivil.boeschung.herleitung]]
- [[opencivil.boeschung.lamellen]]
- [[opencivil.boeschung.pruefen]]
- [[opencivil.boeschung.verfahren]]
- [[opencivil.boeschung.werk]]
- [[opencivil.projekt.aufbau.boeschung]]
- [[opencivil.web.boeschungsdaten]]
