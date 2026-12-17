---
erzeugt: 4789a15282ed
art: modul
tags: [modul]
---
> [!abstract] opencivil/boeschung/lamellen.py
> ein Gleitkörper, in Lamellen geteilt.
> Paket [[opencivil.boeschung]] · [Quelltext](../../opencivil/boeschung/lamellen.py)

## VERANTWORTUNG

Was eine Gleitfläche aus der Böschung schneidet ([[opencivil.boeschung.lamellen#gleitkoerper|gleitkoerper]]) –
ein Gleitkreis oder ein Gleitpolygon, ein Polygonzug –: den Gleitkörper
zwischen ihr und dem Gelände, geteilt in senkrechte Lamellen
([[opencivil.boeschung.lamellen#Lamelle|Lamelle]]), je mit dem Gewicht ihres Bodens, den Lasten darauf, der
Neigung der Gleitfläche, der Schicht und dem Porenwasserdruck an ihrer
Sohle – dazu, was das Wasser an den Enden waagrecht gegen ihn drückt
([[opencivil.boeschung.lamellen#Wasserdruck|Wasserdruck]]). Schneidet sie keinen Gleitkörper, sagt
ein Satzteil, warum. Was die Verfahren daraus rechnen, steht in
[[opencivil.boeschung.verfahren|verfahren]]; wie eine Kraft ihn treibt, die an
ihm angreift – das Wasser an seinen Enden, ein Anker –, sagt er selbst
([[opencivil.boeschung.lamellen#Gleitkoerper.treibt|Gleitkoerper.treibt]]).


## WANN EIN KREIS EINEN GLEITKÖRPER SCHNEIDET

Der Gleitkörper liegt über dem unteren Halbkreis und unter dem Gelände, in
einem Stück. Schneidet der Kreis das Gelände nirgends oder an mehr als zwei
Stellen, gibt es keinen; ebenso, wenn das Gelände dort, wo der Halbkreis
endet, noch über ihm liegt – der Körper wäre oben offen –, oder wenn er
über den Rand des Schnitts hinaus reicht. Dass der obere Halbkreis nie
zählt, ist nach Vorgabe, nicht nachgeschlagen: eine Gleitfläche, die über
den Mittelpunkt stiege, liefe gegen die Drehung.


## WANN EIN GLEITPOLYGON EINEN SCHNEIDET

Ebenso: der Gleitkörper liegt über dem Polygonzug und unter dem Gelände, in
einem Stück, innerhalb des Schnitts. Liegt ein Ende des Zugs unter dem
Gelände, wäre der Körper offen. Senkrecht springen darf der Zug – am
oberen Ende etwa wie ein Riss im Boden –, zurück laufen nicht
([[opencivil.boeschung.pruefen|pruefen]]).


## DIE RICHTUNG UND DIE NEIGUNG

Ein Gleitkreis dreht sich um den Mittelpunkt, dorthin, wohin ihn sein
Gewicht, alle Lasten darauf und das Wasser an seinen Enden treiben. Ein
Gleitpolygon gleitet ohne zu drehen, dorthin, wohin sie ihn waagrecht
schieben (Buch, Kap. 9.1.6). α ist die Neigung der Gleitfläche, positiv, wo sie in Richtung der
Bewegung abfällt: beim Kreis sin α = (x − x_M)/R für einen Körper, der
nach links rutscht, mit umgekehrtem Vorzeichen nach rechts – wie im Buch,
Bild 9.1.6 und Tabelle 17.16 –, beim Polygonzug tan α = dy/dx nach links,
−dy/dx nach rechts.


## DIE LAMELLEN

Ihre Grenzen liegen an jeder Stelle, an der eine Linie knickt, zwei sich
kreuzen oder die Gleitfläche eine schneidet oder knickt: dazwischen ist
jede Linie gerade, und die Mitte steht für die ganze Lamelle. Wo ein
Abschnitt breiter ist als ein Zwanzigstel des Gleitkörpers
([[opencivil.boeschung.lamellen#Konstanten|LAMELLEN]]), teilen weitere Grenzen ihn gleichmässig; Stellen, die
näher als ein Zehntel davon beisammen liegen, sind eine – nach Vorgabe,
nicht nachgeschlagen: das Buch teilt, wo sich die Randbedingungen ändern,
und hält eine allzu feine Teilung für sinnlos (Kap. 9.1.3). Wo die
Gleitfläche knickt oder eine Linie schneidet, bleibt die Grenze dabei immer:
dort ändert sich ihre Neigung oder die Schicht an ihrer Sohle, und die Mitte
stünde sonst nicht für die ganze Lamelle.


## DAS WASSER

Unter dem Grundwasserspiegel wiegt der Boden γ_g, und an der Sohle drückt
das Porenwasser mit u = γ_w · (y_w − y), aus der lotrechten Tiefe unter dem
Spiegel – nach Vorgabe, nicht nachgeschlagen: strömt das Wasser, ist u
kleiner (Kap. 9.1.4 des Buches, mit cos² β), die Zahl liegt also auf der
sicheren Seite. Nach einer raschen Absenkung gilt der Spiegel, wie er dann
zählt ([[opencivil.boeschung.modell#Boeschung.wasserspiegel|wasserspiegel]]).
Steht der Spiegel über dem Gelände, liegt das Wasser als Last auf den
Lamellen. An jedem Ende des Gleitkörpers, wo der Spiegel über der
Gleitfläche steht – über dem Gelände oder in einem Riss, wo ein
Gleitpolygon senkrecht endet –, drückt es waagrecht mit ½ · γ_w · (y_w − y)²
gegen ihn, von der Gleitfläche bis zum Spiegel: totale Gewichte mit
absoluten Porenwasserdrücken, wie in Kap. 9.1.4. Den Riss füllt es bis zum
Spiegel – nach Vorgabe, nicht nachgeschlagen.


## DIE LASTEN

Was auf dem Gelände über einer Lamelle liegt, trägt sie: ständig V, mit
dem Wasser über dem Gelände, veränderlich Q, charakteristisch – wie Q
zählt, sagt der Lastfall ([[opencivil.boeschung.rechner|rechner]]). Wo eine
Last beginnt oder endet, liegt eine Grenze der Lamellen. Für das Erdbeben
weiss jede Lamelle, wie viel von V Wasser ist, und wo der Schwerpunkt
ihres Bodens liegt ([[opencivil.boeschung.erdbeben|erdbeben]]).


## WIE EINE KRAFT AM GLEITKÖRPER ZÄHLT ([[opencivil.boeschung.lamellen#Gleitkoerper.treibt|Gleitkoerper.treibt]])

Beim Kreis ihr Moment um den Mittelpunkt, in der Richtung, in der er sich
dreht, durch R: so zählt sie wie die Kräfte längs der Gleitfläche. Beim
Polygon nach Janbu ihre waagrechte Kraft in der Richtung der Bewegung und
ihre lotrechte, nach unten, mal tan α der Lamelle unter ihr – wie das
Gewicht einer Lamelle.


## EINHEITEN

Orte in m, Gewichte und Kräfte in kN je m Böschung, Drücke in kPa, Winkel
im Bogenmass.

## Inhalt

### Lamelle

```python
class Lamelle(NamedTuple)
```

Eine Lamelle des Gleitkörpers, gerechnet in ihrer Mitte – ein Tupel
statt einer Datenklasse: die Suche legt Hunderttausende an.

- `x: float` – Wo ihre Mitte liegt, in m.
- `b: float` – Ihre Breite Δx, in m.
- `y: float` – Wo die Gleitfläche in ihrer Mitte liegt, in m.
- `h: float` – Wie hoch der Boden über der Gleitfläche steht, in ihrer Mitte, in m.
- `alpha: float` – Die Neigung der Gleitfläche, im Bogenmass – positiv, wo sie in Richtung der Bewegung abfällt.
- `G: float` – Das Gewicht des Bodens in ihr, in kN/m.
- `V: float` – Die ständige Last auf ihr, in kN/m: das Wasser über dem Gelände und die ständigen Lasten.
- `u: float` – Der Porenwasserdruck an ihrer Sohle, in kPa.
- `schicht: Schicht` – Die Schicht an ihrer Sohle: ihr Boden trägt.
- `Q: float = 0.0` – Die veränderliche Last auf ihr, charakteristisch, in kN/m – wie sie zählt, sagt der Lastfall.
- `wasser: float = 0.0` – Was von V Wasser über dem Gelände ist, in kN/m – im Erdbeben schwingt es nicht mit.
- `schwerpunkt: float = 0.5` – Wo der Schwerpunkt ihres Bodens liegt, als Anteil ihrer Höhe h über der Gleitfläche: 0.5 in der Mitte, tiefer, wo unten schwererer Boden liegt. Dort greift im Erdbeben die Ersatzkraft des Bodens an.

### Wasserdruck

```python
@dataclass(frozen=True)
class Wasserdruck
```

Das Wasser, das an einem Ende waagrecht gegen den Gleitkörper drückt: über dem Gelände oder in einem Riss.

- `x: float` – An welchem Ende, in m.
- `H: float` – Wie stark, in kN/m.
- `y: float` – Wo es angreift, in m: ein Drittel seiner Höhe über der Gleitfläche.
- `nach: int` – Wohin es drückt: +1 nach rechts – am linken Ende –, -1 nach links.
- `im_riss: bool = False` – Ob es in einem Riss steht: die Gleitfläche endet dort unter dem Gelände.

#### Wasserdruck.ort

```python
@property
def ort(self) -> Punkt
```

Wo es angreift, in m.

#### Wasserdruck.kraft

```python
@property
def kraft(self) -> Tuple[float, float]
```

Wie es drückt, `(H_x, H_y)` in kN/m: waagrecht.

### Gleitkoerper

```python
@dataclass(frozen=True)
class Gleitkoerper
```

Was eine Gleitfläche aus der Böschung schneidet, in Lamellen.

- `flaeche: Gleitflaeche`
- `lamellen: Tuple[Lamelle, ...]`
- `richtung: int` – Wohin er rutscht: -1 nach links, +1 nach rechts.
- `ein: Punkt` – Wo die Gleitfläche links aus dem Gelände tritt, in m.
- `aus: Punkt` – Wo rechts.
- `wasserdruecke: Tuple[Wasserdruck, ...] = ()`

#### Gleitkoerper.kreis

```python
@property
def kreis(self) -> bool
```

Ob seine Gleitfläche ein Kreis ist – sonst ein Polygonzug.

#### Gleitkoerper.unten

```python
def unten(self, x: float) -> float
```

Wo seine Gleitfläche bei `x` liegt, in m – `x` zwischen [[opencivil.boeschung.lamellen#Gleitkoerper|ein]] und [[opencivil.boeschung.lamellen#Gleitkoerper|aus]].

#### Gleitkoerper.linie

```python
def linie(self, bogenstuecke: int) -> List[Punkt]
```

Die Gleitfläche als Linienzug von [[opencivil.boeschung.lamellen#Gleitkoerper|ein]] bis [[opencivil.boeschung.lamellen#Gleitkoerper|aus]], in m:
beim Polygon mit jedem Knick dazwischen, beim Kreis aus
`bogenstuecke` gleich langen Stücken.

#### Gleitkoerper.treibt

```python
def treibt(self, P: Punkt, K: Tuple[float, float]) -> float
```

Was die Kraft `K` = (K_x, K_y) in kN/m, die in `P` an ihm
angreift, ihn treibt, in kN/m – siehe Dateikopf: beim Kreis ihr
Moment um den Mittelpunkt, in der Richtung, in der er sich dreht,
durch R; beim Polygon nach Janbu ihre Kraft waagrecht in seiner
Richtung und ihre Kraft lotrecht nach unten mal tan α der Lamelle
unter P – wie das Gewicht einer Lamelle.

#### Gleitkoerper.hebel

```python
def hebel(self, P: Punkt, K: Tuple[float, float]) -> float
```

Beim Kreis der Hebelarm der Kraft `K` in `P` um den Mittelpunkt,
in m, mit Vorzeichen: positiv, wo sie ihn in seine Drehung treibt –
so treibt sie ihn mit \|K\| · a / R.

#### Gleitkoerper.lamelle_bei

```python
def lamelle_bei(self, x: float, seite: float=0.0) -> Lamelle
```

Die Lamelle bei `x` – an der Grenze zweier die auf der Seite, in
die `seite` zeigt, ohne Seite die linke; vor dem ersten Ende die
erste, hinter dem letzten die letzte.

#### Gleitkoerper.traegt

```python
def traegt(self, P: Punkt, seite: float=0.0) -> bool
```

Ob `P` an ihm liegt: zwischen seinen Enden, auf oder über seiner
Gleitfläche – an einem Ende nur, wo `seite` in ihn hinein zeigt.

#### Gleitkoerper.austritt

```python
def austritt(self, P: Punkt, d: Tuple[float, float]) -> Optional[float]
```

Wie weit von `P` in der Richtung `d`, einem Einheitsvektor, die
Gleitfläche liegt, in m: beim Kreis, wo die Gerade den unteren
Halbkreis zwischen den Enden nach unten verlässt; beim Polygon, wo sie
seinen Zug zuerst kreuzt. None, wo sie es nicht tut.

### _strahl

```python
def _strahl(P: Punkt, d: Tuple[float, float], a: Punkt, b: Punkt) -> Optional[float]
```

Wie weit von P in der Richtung d die Strecke a–b liegt, in m – None, wo die Gerade sie nicht trifft.

### gleitkoerper

```python
def gleitkoerper(b: Boeschung, flaeche: Gleitflaeche, gamma_w: float=0.0) -> Union[Gleitkoerper, str]
```

Der Gleitkörper, den `flaeche` aus der Böschung `b` schneidet –
oder, warum es keinen gibt, als Satzteil. `gamma_w` in kN/m³ zählt nur
am Grundwasser. `b` muss gezeichnet sein: ihre Linien lassen sich lesen.

### _kreiskoerper

```python
def _kreiskoerper(b: Boeschung, kreis: Gleitkreis, gamma_w: float) -> Union[Gleitkoerper, str]
```

Der Gleitkörper eines Kreises – siehe Dateikopf.

### _polygonkoerper

```python
def _polygonkoerper(b: Boeschung, zug: Linie, gamma_w: float) -> Union[Gleitkoerper, str]
```

Der Gleitkörper eines Gleitpolygons – siehe Dateikopf.

### _wasser

```python
def _wasser(b: Boeschung, enden: Tuple[Punkt, Punkt], gamma_w: float) -> List[Wasserrohling]
```

Das Wasser an den Enden des Körpers, wo der Spiegel über ihrer
Gleitfläche steht (`enden`): links drückt es nach rechts, rechts nach
links – in einem Riss, wo die Gleitfläche unter dem Gelände endet.

### _schnitte

```python
def _schnitte(xa: float, ya: float, k: float, kreis: Gleitkreis) -> List[float]
```

Wo die Gerade durch (xa, ya) mit der Steigung k den Kreis schneidet: x, in m.

### _kreisbereich

```python
def _kreisbereich(b: Boeschung, kreis: Gleitkreis) -> Union[Tuple[float, float], str]
```

Von wo bis wo das Gelände über dem unteren Halbkreis liegt, in m – oder,
warum es keinen Gleitkörper gibt. Auf jeder geraden Strecke des Geländes
wechselt das nur, wo sie den Kreis schneidet oder die Höhe des
Mittelpunkts kreuzt: dazwischen sagt die Mitte, wie es steht.

### _kreisenden

```python
def _kreisenden(b: Boeschung, kreis: Gleitkreis, teil: Tuple[float, float], lo: float, hi: float) -> Union[Tuple[float, float], str]
```

Ein Ende, an dem das Gelände noch über dem Bogen liegt: dort endet der Schnitt – oder der Halbkreis.

### _polygonbereich

```python
def _polygonbereich(b: Boeschung, zug: Linie) -> Union[Tuple[float, float], str]
```

Von wo bis wo das Gelände über dem Polygonzug liegt, in m – oder, warum
es keinen Gleitkörper gibt. Beide sind zwischen ihren Punkten gerade:
dort ändert ihr Abstand sein Vorzeichen höchstens einmal.

### _anfuegen

```python
def _anfuegen(teile: List[List[float]], von: float, bis: float) -> None
```

Ein Stück, in dem das Gelände über der Gleitfläche liegt – am vorigen angehängt, wo es an ihm beginnt.

### _ein_stueck

```python
def _ein_stueck(teile: List[List[float]]) -> Union[Tuple[float, float], str]
```

Das eine Stück, über dem das Gelände liegt – oder, warum keines: keines, oder mehr als eines.

### _linien

```python
def _linien(b: Boeschung) -> List[Linie]
```

Die Linien des Schnitts, an denen sich etwas ändert: die Oberkanten der Schichten, das Grundwasser.

### _kreisstellen

```python
def _kreisstellen(b: Boeschung, kreis: Gleitkreis, xa: float, xb: float) -> List[float]
```

Wo der untere Halbkreis eine Linie schneidet, zwischen `xa` und `xb`: x, in m.

### _grenzen

```python
def _grenzen(b: Boeschung, xa: float, xb: float, fest: Iterable[float]) -> List[float]
```

Die Grenzen der Lamellen von `xa` bis `xb`, an den Stellen der
Böschung und denen der Gleitfläche (`fest`), wo sie knickt oder eine
Linie schneidet – siehe Dateikopf.

### _paare

```python
def _paare(grenzen: List[float]) -> List[Tuple[float, float]]
```

Je Lamelle ihre Grenzen links und rechts.

### _roh

```python
def _roh(b: Boeschung, x0: float, x1: float, y: float, gamma_w: float) -> Lamelle
```

Eine Lamelle von `x0` bis `x1` über der Gleitfläche, die in ihrer
Mitte auf `y` liegt – noch ohne Neigung, α = 0: die hängt an der
Richtung des ganzen Körpers. Die Lasten je nach Art: ständig zum Wasser
über dem Gelände, veränderlich für sich.


## Konstanten

- `LAMELLEN = 20` – In wie viele Lamellen der Gleitkörper mindestens geteilt wird – siehe Dateikopf.
- `Gleitflaeche = Union[Gleitkreis, Linie]` – Eine Gleitfläche: ein Gleitkreis oder ein Gleitpolygon, ein Polygonzug.
- `KEIN_SCHNITT = T('schneidet das Gelände nicht')` – Warum eine Gleitfläche keinen Gleitkörper schneidet – je ein Satzteil hinter «Der Gleitkreis G1» oder «Das Gleitpolygon P1».
- `MEHRFACH = T('schneidet das Gelände an mehr als zwei Stellen – der Gleitkörper z…`
- `OFFEN = T('tritt höher als sein Mittelpunkt aus dem Gelände – der Mittelpunkt…`
- `UNTER_GELAENDE = T('endet unter dem Gelände – der Gleitkörper wäre offen: seine Enden …`
- `RAND = T('reicht über den Rand des Schnitts hinaus')`
- `Wasserrohling = Tuple[float, float, float, int, bool]` – Ein Wasserdruck, noch ohne Richtung des Körpers: Ende, H, wo es angreift, wohin es drückt, ob im Riss.

## Braucht

- [[opencivil.boeschung.modell]]
- [[opencivil.core.sprache]]

## Gebraucht von

- [[opencivil.boeschung.halt]]
- [[opencivil.boeschung.nachweis]]
- [[opencivil.boeschung.polygonsuche]]
- [[opencivil.boeschung.rechner]]
- [[opencivil.boeschung.suche]]
- [[opencivil.boeschung.verfahren]]
- [[opencivil.boeschung.werk]]
- [[opencivil.web.boeschungsdaten]]
