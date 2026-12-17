---
erzeugt: d739d06de24b
art: modul
tags: [modul]
---
> [!abstract] opencivil/boeschung/suche.py
> der ungünstigste Gleitkreis eines Suchrasters.
> Paket [[opencivil.boeschung]] · [Quelltext](../../opencivil/boeschung/suche.py)

## VERANTWORTUNG

Je Suchraster ([[opencivil.boeschung.modell#Suchraster|Suchraster]]) jeder seiner
Kreise – jeder Mittelpunkt mit jedem Radius –, in Lamellen geschnitten und
nur bis zur Zahl F gerechnet, im ungünstigeren Lastfall und mit dem, was
Wände und Anker halten ([[opencivil.boeschung.rechner#Rechner.zahl|zahl]]);
der ungünstigste davon und, wo verlangt, von ihm aus die Suche nach einem
noch ungünstigeren ([[opencivil.boeschung.suche#raster_rechnen|raster_rechnen]]). Die Herleitung mit allen
Lamellen entsteht danach nur für den Kreis, den die Suche fand
([[opencivil.boeschung.werk|werk]]).


## WAS ZÄHLT

Ein Kreis zählt, wenn er einen Gleitkörper schneidet
([[opencivil.boeschung.lamellen|lamellen]]), der mindestens t_min tief reicht –
gemessen in der Mitte seiner tiefsten Lamelle – und der nicht zur Hälfte
oder mehr in einem ausgeschlossenen liegt ([[opencivil.boeschung.suche#anteil_in|anteil_in]], [[opencivil.boeschung.suche#Konstanten|ANTEIL]]).
Die Hälfte ist nach Vorgabe, nicht nachgeschlagen: wer nur fallen liesse,
was ganz im ausgeschlossenen liegt, fände gleich daneben fast denselben
Körper wieder, ein paar Zentimeter länger – so aber einen, der sich
wirklich unterscheidet. Was ganz in ihm liegt, fällt ohnehin.


## DIE SUCHE

nach Vorgabe, nicht nachgeschlagen
Vom ungünstigsten Kreis des Rasters aus sucht ein Simplex nach Nelder und
Mead ([[opencivil.boeschung.suche#kleinstes|kleinstes]]): vier Kreise, der erste der des Rasters, die
anderen je um den Abstand der Mittelpunkte in x und y oder der Radien
daneben. Der ungünstigste der vier – der mit dem grössten F – wird
immer wieder ersetzt: an der Mitte der anderen gespiegelt, weiter
gestreckt, wo das hilft, sonst gestaucht; hilft nichts, rücken alle zum
besten hin. Liegen die vier weniger als 5 mm auseinander, beginnt sie beim
besten noch einmal, halb so weit, und endet, wo das nichts mehr bringt
oder sie 400 Kreise gerechnet hat – dann sagt es ein grauer Hinweis
([[opencivil.boeschung.suche#Rasterergebnis.angehalten|Rasterergebnis.angehalten]]). Ein Kreis, der nicht zählt, ist für sie
keiner. Warum kein Schritt Richtung um Richtung: der ungünstigste Kreis
geht oft genau durch den Fuss der Böschung, und dort hat F einen Knick –
wer nur x, y oder r allein ändert, verlässt diese Kreise und findet nichts
Besseres, obwohl Mittelpunkt und Radius gemeinsam noch weiter könnten. Am
Hang des Buchs blieb eine solche Suche bei F = 1.159 stehen; der Simplex
findet 1.147, aus jedem Raster. Er findet den tiefsten Punkt der Mulde,
in der der Kreis des Rasters liegt – eine andere Mulde nicht: die zeigt
das Raster.


## AM RAND

Liegt der ungünstigste Kreis des Rasters an dessen Rand – sein Mittelpunkt
auf einer Seite des Vierecks, sein Radius der kleinste oder der grösste –,
kann draussen ein ungünstigerer liegen; das sagt [[opencivil.boeschung.suche#Rasterergebnis|Rasterergebnis.am_rand]].


## AM RAND DES SCHNITTS

Reicht der Gleitkörper, den die Suche fand, bis an den Rand des Schnitts
([[opencivil.boeschung.suche#am_schnittrand|am_schnittrand]]), kann dahinter ein ungünstigerer liegen: dort
endet der Schnitt, nicht der Boden.


## AUSSCHLIESSEN

Wer den gefundenen Kreis ausschliesst, bekommt einen Gleitkreis mit
Mittelpunkt und Radius auf den Zentimeter, wie im Zeichenfenster
([[opencivil.boeschung.suche#ausschliessend|ausschliessend]]). Er gilt nur, wenn der gefundene Körper zur
Hälfte oder mehr in seinem liegt – dann fällt der gefundene aus der
nächsten Suche. Reicht der gefundene bis an den Rand des Schnitts, kann
der gerundete darüber hinaus ragen und schneidet keinen Gleitkörper mehr:
dann nimmt es ihn einen, notfalls zwei Zentimeter kleiner. Taugt keiner,
gibt es keinen.


## EINHEITEN

Orte und Radien in m.

## Inhalt

### Rasterergebnis

```python
@dataclass
class Rasterergebnis
```

Was ein Suchraster ergab: jeder Mittelpunkt, der ungünstigste Kreis, die Suche.

- `raster: Suchraster`
- `mittelpunkte: List[List[Punkt]]` – Wie [[opencivil.boeschung.modell#Suchraster.mittelpunkte|mittelpunkte]], `[j][i]`.
- `radien: List[float]`
- `werte: List[List[Optional[float]]]` – Je Mittelpunkt das kleinste F seiner Radien, `[j][i]` – None, wo keiner zählt, ∞, wo nichts treibt.
- `anzahl: int = 0`
- `ohne_koerper: int = 0` – Wie viele Kreise keinen Gleitkörper schneiden.
- `zu_flach: int = 0` – Wie viele einen schneiden, der weniger tief reicht als t_min.
- `ausgeschlossen: int = 0` – Wie viele einen schneiden, der ganz in einem ausgeschlossenen liegt.
- `bester: Optional[Gleitkreis] = None` – Der ungünstigste Kreis des Rasters – None, wo keiner zählt.
- `F_raster: float = math.inf`
- `am_rand: Tuple[str, ...] = ()` – Woran der ungünstigste Kreis am Rand des Rasters liegt, je als Satzteil – siehe Dateikopf.
- `gefunden: Optional[Gleitkreis] = None` – Der ungünstigste Kreis nach der Suche – ohne Suche der des Rasters.
- `F: float = math.inf`
- `gerechnet: int = 0` – Wie viele Kreise die Suche rechnete, den ersten mitgezählt.

#### Rasterergebnis.zaehlen

```python
@property
def zaehlen(self) -> int
```

Wie viele Kreise des Rasters zählen.

#### Rasterergebnis.angehalten

```python
@property
def angehalten(self) -> bool
```

Ob die Suche bei [[opencivil.boeschung.suche#Konstanten|HOECHSTENS]] anhielt, ehe der Simplex sich zusammenzog.

### beschreibung

```python
def beschreibung(raster: Suchraster) -> str
```

Was ein Raster rechnet, als Satzteil: «10 × 10 Mittelpunkte, je 11 Radien von 5.00 bis 15.00 m: 1100 Kreise».

### gruende

```python
def gruende(erg: Rasterergebnis) -> List[str]
```

Warum Kreise des Rasters nicht zählen, je Grund wie viele: «489 schneiden keinen Gleitkörper».

### anteil_in

```python
def anteil_in(k: Gleitkoerper, aussen: Gleitkoerper) -> float
```

Welcher Teil der Fläche des Gleitkörpers `k` in `aussen` liegt,
Lamelle um Lamelle in ihrer Mitte: beide reichen bis zum Gelände, also
liegt dort im anderen, was über der tieferen der beiden Gleitflächen steht.

### ausschliessend

```python
def ausschliessend(b: Boeschung, k: Gleitkoerper, gamma_w: float) -> Optional[Gleitkreis]
```

Ein Gleitkreis, der den Gleitkörper `k` in der Böschung `b`
ausschliesst, auf [[opencivil.boeschung.suche#Konstanten|STELLEN]] gerundet – siehe Dateikopf. None, wo
keiner taugt.

### am_schnittrand

```python
def am_schnittrand(b: Boeschung, k: Gleitkoerper) -> bool
```

Ob der Gleitkörper `k` bis an den Rand des Schnitts reicht, bis auf [[opencivil.boeschung.suche#Konstanten|SCHNITTRAND]].

### Bewertung

```python
class Bewertung
```

F einer Gleitfläche, wie die Suche es braucht – eines Kreises oder eines
Polygonzugs: None, wo sie nicht zählt – und je Grund, wie oft
([[opencivil.boeschung.suche#Bewertung|ohne_koerper]], [[opencivil.boeschung.suche#Bewertung|zu_flach]], [[opencivil.boeschung.suche#Bewertung|ausgeschlossen]]).

### raster_rechnen

```python
def raster_rechnen(rechner: Rechner, raster: Suchraster, verfahren: Lamellenverfahren, aussen: Sequence[Gleitkoerper]=()) -> Rasterergebnis
```

Jeder Kreis des Rasters `raster` in der Böschung des `rechner`, der
ungünstigste und die Suche von ihm aus – siehe Dateikopf. `aussen`
sind die Gleitkörper der ausgeschlossenen Kreise.

### _am_rand

```python
def _am_rand(raster: Suchraster, i: int, j: int, n: int) -> Tuple[str, ...]
```

Woran der Kreis `(i, j, n)` am Rand des Rasters liegt – siehe Dateikopf.

### _weiter

```python
def _weiter(erg: Rasterergebnis, bewerten: Bewertung) -> None
```

Die Suche vom ungünstigsten Kreis des Rasters aus – siehe Dateikopf.

### kleinstes

```python
def kleinstes(f: Callable[[Sequence[float]], Optional[float]], start: Sequence[float], wert: float, schritte: Sequence[float], fein: float=FEIN, hoechstens: int=HOECHSTENS) -> Tuple[Tuple[float, ...], float, int]
```

Wo `f` von `start` aus am kleinsten wird – mit einem Simplex nach
Nelder und Mead, die Ecken zu Beginn je um `schritte` neben dem Start,
und von seinem besten Punkt aus noch einmal halb so weit, solange das
etwas bringt (siehe Dateikopf); höchstens `hoechstens` Stellen.
`wert` ist f am Start; None heisst, an einer Stelle gilt f nicht. Gibt
die Stelle, ihren Wert und wie viele Stellen gerechnet wurden.

### _simplex

```python
def _simplex(an: Callable[[Tuple[float, ...]], float], start: Ecke, weite: Sequence[float], fein: float, weiter: Callable[[], bool]) -> Ecke
```

Ein Lauf des Simplex von `start` aus, bis seine Ecken näher als `fein` beisammen liegen.

### _zu

```python
def _zu(an: Callable[[Tuple[float, ...]], float], ziel: Tuple[float, ...], p: Tuple[float, ...]) -> Ecke
```

Die Ecke `p`, halb zum `ziel` gerückt.


## Konstanten

- `ANTEIL = 0.5` – Ab welchem Anteil seiner Fläche in einem ausgeschlossenen ein Gleitkörper wegfällt.
- `FEIN = 0.005` – Wie fein die Suche zuletzt schreitet, in m, und wie viele Kreise sie höchstens rechnet.
- `HOECHSTENS = 400`
- `STELLEN = 2` – Auf wie viele Stellen nach dem Komma, in m, ein Kreis zum Ausschliessen gerundet wird.
- `SCHNITTRAND = 0.01` – Wie nahe ein Gleitkörper dem Rand des Schnitts kommt, ehe er als dort gilt, in m.
- `RAND_MITTE = T('sein Mittelpunkt auf einer Seite des Rasters')` – Was am Rand des Rasters liegen kann, je als Satzteil.
- `RAND_KLEIN = T('sein Radius der kleinste')`
- `RAND_GROSS = T('sein Radius der grösste')`
- `Ecke = Tuple[Tuple[float, ...], float]` – Eine Ecke des Simplex: die Stelle und f dort.

## Braucht

- [[opencivil.boeschung.lamellen]]
- [[opencivil.boeschung.modell]]
- [[opencivil.boeschung.rechner]]
- [[opencivil.boeschung.verfahren]]
- [[opencivil.core.sprache]]

## Gebraucht von

- [[opencivil.boeschung.nachweis]]
- [[opencivil.boeschung.polygonsuche]]
- [[opencivil.boeschung.werk]]
- [[opencivil.web.boeschungsdaten]]
