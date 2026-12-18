---
erzeugt: a0df0f182724
art: modul
tags: [modul]
---
> [!abstract] opencivil/fachwerkmodell/grundstruktur.py
> die Knoten und die möglichen Stäbe einer Scheibe.
> Paket [[opencivil.fachwerkmodell]] · [Quelltext](../../opencivil/fachwerkmodell/grundstruktur.py)

## VERANTWORTUNG

Die Grundstruktur des Verfahrens Ground Structure (He, Gilbert & Song
2019): Knoten in einem Raster, soweit sie im Material liegen
([[opencivil.fachwerkmodell.grundstruktur#grundstruktur|grundstruktur]]). Zwischen je zwei Knoten ein möglicher Stab, wenn
er ganz im Material liegt – auf dem Rand eines Lochs zählt, quer durch
sein Inneres nicht; ein Stück auf einem Rand nur, wo auf einer Seite
Material ist: unter einer Türe, deren Schwelle auf dem Rand der Scheibe
liegt, ist keines. Liefe ein Stab über einen dritten Knoten, fällt er weg:
aus zwei kürzeren ist er schon da, und doppelt trüge er dieselbe Kraft auf
zwei Wegen.


## DAS RASTER

Seine Linien liegen alle h, von der Ecke unten links des Rechtecks um die
Scheiben an. Dazu geht durch jedes Lager, jede Last und jede Ecke an einem
waagrechten oder senkrechten Rand eine waagrechte und eine senkrechte
Linie ([[opencivil.fachwerkmodell.grundstruktur#_besondere|_besondere]], [[opencivil.fachwerkmodell.grundstruktur#_linien|_linien]]). Knoten ist jeder
Schnittpunkt zweier Linien im Material, mit den genauen Koordinaten des
Lagers, der Last oder der Ecke, die dort liegt; die Ecken zwischen zwei
schrägen Rändern sind Knoten für sich.

Warum: mit «Zug nur waagrecht und senkrecht» trägt ein Zugband nur
waagrecht oder senkrecht von Knoten zu Knoten – wie eine Bewehrung, die
längs der Ränder einer Öffnung liegt und an Lagern und Lasten verankert
ist. Bis 2026-12-17 waren Lager, Lasten und Ecken einzelne Knoten neben dem
Raster: lag eine Ecke der Türe neben seinen Linien, hatte sie dort keinen
Nachbarn, und kein Band liess sich um die Türe herum verankern. Die
Wandscheibe mit Türe ging so im Raster von 1 m nicht auf – bei (6, 0)
blieben 158.3 kN offen –, bei 0.75 m schon und bei 0.8 m wieder nicht: je
nachdem, ob die Linien zufällig die Kanten der Türe trafen. Ohne den
Schalter ging es immer auf, aber das Fachwerk hing ebenso am Zufall der
Rasterweite. Eine Ecke zwischen zwei schrägen Rändern bekommt keine
Linien: an ihren Rändern liegt ohnehin kein Zugband, und ein rundes Loch,
als Vieleck mit 32 Ecken gezeichnet, gäbe sonst schon im Raster von 1 m
über 800 Knoten. Beides ist nach Vorgabe, nicht nachgeschlagen.


## DAS GLEICHGEWICHT

Je Knoten zwei Richtungen, x und y; wo ein Lager hält, fällt die Richtung
weg – dort nimmt es die Kraft. Die übrigen sind die Zeilen des
Gleichgewichts ([[opencivil.fachwerkmodell.grundstruktur#Grundstruktur|Grundstruktur.zeilen]]): an jeder ist die Summe der
Stabkräfte gleich der Last, mit umgekehrtem Vorzeichen
([[opencivil.fachwerkmodell.grundstruktur#Grundstruktur|Grundstruktur.spalte]]).


## DIE GRENZE

Mehr als [[opencivil.fachwerkmodell.grundstruktur#Konstanten|HOECHSTENS_KNOTEN]] Knoten sucht das Werkzeug nicht: die
möglichen Stäbe wachsen mit dem Quadrat der Knoten, bei 300 Knoten sind es
gegen 17 000. Die Grenze ist nach Vorgabe, nicht nachgeschlagen.

## Inhalt

### ZuVieleKnoten

```python
class ZuVieleKnoten(Exception)
```

Das Raster ist zu fein: der Satz sagt, wie viele Knoten es gäbe und was zu tun ist.

### Grundstruktur

```python
@dataclass(frozen=True)
class Grundstruktur
```

Knoten, mögliche Stäbe und die Zeilen des Gleichgewichts einer Scheibe.

- `modell: Modell`
- `knoten: Tuple[Punkt, ...]` – In m: Zeile um Zeile des Rasters von unten, dann die Ecken zwischen zwei schrägen Rändern.
- `staebe: Tuple[Tuple[int, int], ...]` – Je möglicher Stab seine zwei Knoten.
- `laengen: Tuple[float, ...]`
- `zeilen: Dict[Tuple[int, int], int]` – `(knoten, richtung)` -> Zeile des Gleichgewichts; Richtung 0 ist x, 1 ist y.
- `last: Tuple[float, ...]` – Je Zeile die Last in N.
- `weite: float`
- `aufschlag: Tuple[float, ...] = ()` – Je Stab, wie viel mal mehr er in der Optimierung kostet, als seine Länge sagt – leer, wenn jeder nur seine Länge kostet. Das Verfahren SIMP verteuert so, was neben seiner Form liegt ([[opencivil.fachwerkmodell.skelett|skelett]]).

#### Grundstruktur.kosten

```python
@cached_property
def kosten(self) -> Tuple[float, ...]
```

Je Stab, was er je Einheit Kraft in der Optimierung kostet: seine Länge, mit dem Aufschlag.

#### Grundstruktur.spalten

```python
@cached_property
def spalten(self) -> Tuple[Spalte, ...]
```

Je Stab, was er mit der Kraft 1 (Zug) zu den Zeilen gibt: an seinem
ersten Knoten seine Richtung zum zweiten negativ, am zweiten positiv –
dort, wo kein Lager hält.

#### Grundstruktur.achsparallel

```python
@cached_property
def achsparallel(self) -> Tuple[bool, ...]
```

Je Stab, ob er waagrecht oder senkrecht liegt ([[opencivil.fachwerkmodell.grundstruktur#liegt_achsparallel|liegt_achsparallel]]).

#### Grundstruktur.knoten_bei

```python
def knoten_bei(self, p: Punkt) -> Optional[int]
```

Der Knoten an `p` – ein Lager oder eine Last steht genau auf einem.

### grundstruktur

```python
def grundstruktur(modell: Modell, weite: float, drin: Optional[Callable[[Punkt], bool]]=None, liegt: Optional[Callable[[Punkt, Punkt], bool]]=None) -> Grundstruktur
```

Die Grundstruktur der Scheibe mit der Rasterweite `weite` in m. Das
Modell ist geprüft ([[opencivil.fachwerkmodell.pruefen#pruefen|pruefen]]):
es hat eine Scheibe, Lager und Lasten, alle im Material.
Wirft [[opencivil.fachwerkmodell.grundstruktur#ZuVieleKnoten|ZuVieleKnoten]], wenn das Raster zu fein ist.

`drin` sagt, wo ein Knoten liegen darf, `liegt`, ob ein Stab von
einem Punkt zum andern – ohne beide im Material.

### aus_staeben

```python
def aus_staeben(modell: Modell, knoten: Sequence[Punkt], staebe: Sequence[Tuple[int, int]], weite: float, aufschlag: Sequence[float]=()) -> Grundstruktur
```

Eine Grundstruktur aus gegebenen Knoten und Stäben – so liest auch das
Verfahren SIMP sein Fachwerk ([[opencivil.fachwerkmodell.skelett|skelett]]),
mit einem `aufschlag` je Stab ([[opencivil.fachwerkmodell.grundstruktur#Grundstruktur|Grundstruktur.aufschlag]]).
Jedes Lager und jede Last steht genau auf einem Knoten.

### liegt_achsparallel

```python
def liegt_achsparallel(p: Punkt, q: Punkt) -> bool
```

Ob ein Stab von `p` nach `q` waagrecht oder senkrecht liegt – bis auf [[opencivil.fachwerkmodell.grundstruktur#Konstanten|ACHSPARALLEL]].

### _besondere

```python
def _besondere(modell: Modell, drin: Callable[[Punkt], bool]) -> Tuple[List[Punkt], List[Punkt]]
```

Die Punkte, durch die Linien des Rasters gehen – Lager, Lasten und die
Ecken an einem waagrechten oder senkrechten Rand – und die übrigen
Ecken, je soweit im Material.

### _linien

```python
def _linien(anfang: float, weite: float, felder: int, besondere: Sequence[float]) -> List[float]
```

Die Linien des Rasters in einer Richtung, aufsteigend: alle `weite` ab
`anfang`, `felder` Felder weit, dazu eine durch jeden Wert in
`besondere`. Näher als [[opencivil.decke.geometrie#Konstanten|geo.TOLERANZ]] an einem besonderen Wert
fällt eine Linie der Weite weg; besondere so nahe beieinander teilen
sich eine, die des kleinsten.

### _platz_von

```python
def _platz_von(linien: Linien, p: Punkt) -> Optional[Tuple[int, int]]
```

Der Platz `(i, j)` im Raster, auf dem `p` liegt, bis auf [[opencivil.decke.geometrie#Konstanten|geo.TOLERANZ]] – sonst `None`.

### _netz

```python
def _netz(modell: Modell, weite: float, drin: Callable[[Punkt], bool]) -> Optional[Tuple[List[Punkt], Dict[Tuple[int, int], int], Linien]]
```

Die Knoten – Zeile um Zeile des Rasters von unten, dann die Ecken für
sich –, je Platz `(i, j)` im Raster sein Knoten und die Linien des
Rasters in x und in y; `None`, wenn das Raster mehr als
[[opencivil.fachwerkmodell.grundstruktur#Konstanten|HOECHSTENS_RASTERPUNKTE]] Punkte hätte. Ein Lager, eine Last oder
eine Ecke gibt ihrem Knoten ihre genauen Koordinaten.

### _knoten

```python
def _knoten(modell: Modell, weite: float, drin: Callable[[Punkt], bool]) -> Tuple[List[Punkt], Dict[Tuple[int, int], int], Linien]
```

[[opencivil.fachwerkmodell.grundstruktur#_netz|_netz]] – oder [[opencivil.fachwerkmodell.grundstruktur#ZuVieleKnoten|ZuVieleKnoten]], wenn es mehr als [[opencivil.fachwerkmodell.grundstruktur#Konstanten|HOECHSTENS_KNOTEN]] gäbe.

### _passt

```python
def _passt(modell: Modell, weite: float, drin: Callable[[Punkt], bool]) -> bool
```

Ob das Raster der Weite `weite` höchstens [[opencivil.fachwerkmodell.grundstruktur#Konstanten|HOECHSTENS_KNOTEN]] Knoten hat.

### _zu_viele

```python
def _zu_viele(modell: Modell, weite: float, drin: Callable[[Punkt], bool], anzahl: str) -> str
```

Der Satz, wenn das Raster zu fein ist – mit der feinsten Rasterweite
auf 5 cm, die passt: ab der, die die Fläche der Scheiben gibt, Schritt
um Schritt gröber. Passt auch ein Raster nicht, das nur seine Ränder
hätte, liegt es an den Linien durch Lager, Lasten und Ecken.

### _staebe

```python
def _staebe(knoten: Sequence[Punkt], platz: Dict[Tuple[int, int], int], linien: Linien, liegt: Callable[[Punkt, Punkt], bool]) -> List[Tuple[int, int]]
```

Je zwei Knoten ein Stab, wenn kein dritter auf ihm liegt und er ganz im Material ist (`liegt`).

### _auf_dem_raster

```python
def _auf_dem_raster(knoten: Sequence[Punkt], platz: Dict[Tuple[int, int], int], linien: Linien, a: Punkt, b: Punkt, zwischen: Sequence[Optional[Tuple[int, int]]]) -> bool
```

Ob ein Knoten des Rasters auf der Strecke `a → b` liegt, nicht an
ihren Enden. Er läge auf einer Linie zwischen den Enden: gesucht wird,
wo die Strecke die Linien der Richtung kreuzt, in der weniger zwischen
ihren Enden liegen – `zwischen` sagt je Richtung, welche, `None`
in der Richtung, in der die Strecke nicht vorankommt.

### _auf_innen

```python
def _auf_innen(p: Punkt, a: Punkt, b: Punkt) -> bool
```

Ob `p` auf der Strecke `a → b` liegt, nicht an ihren Enden.

### im_material

```python
def im_material(modell: Modell, umrisse: Sequence[Sequence[Punkt]], a: Punkt, b: Punkt) -> bool
```

Ob die Strecke `a → b` ganz im Material liegt: geteilt, wo sie einen
Rand trifft, liegt jedes Stück ganz innen, ganz aussen oder auf einem
Rand – seine Mitte sagt, welches. Ein Stück auf einem Rand braucht
Material auf einer Seite, [[opencivil.fachwerkmodell.grundstruktur#Konstanten|NEBEN_DEM_RAND]] daneben.


## Konstanten

- `HOECHSTENS_KNOTEN = 600` – Wie viele Knoten die Grundstruktur höchstens hat – nach Vorgabe, nicht nachgeschlagen.
- `HOECHSTENS_RASTERPUNKTE = 200000` – Ab wie vielen Punkten im Rechteck um die Scheibe das Raster gar nicht erst gelegt wird.
- `NEBEN_DEM_RAND = 100 * geo.TOLERANZ` – Wie weit neben einem Stück auf einem Rand nach Material gesucht wird, in m: weit über der Rundung der Geometrie, weit unter jedem Mass einer Scheibe.
- `ACHSPARALLEL = 1e-09` – Wie weit ein waagrechter oder senkrechter Stab von seiner Richtung abweichen darf, bezogen auf seine Länge – nur so weit, wie Rundung reicht (nach Vorgabe).

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.decke.geometrie]]
- [[opencivil.fachwerkmodell.modell]]
- [[opencivil.fachwerkmodell.optimierung]]

## Gebraucht von

- [[opencivil.fachwerkmodell.skelett]]
- [[opencivil.fachwerkmodell.suche]]
- [[opencivil.fachwerkmodell.verfahren]]
- [[opencivil.fachwerkmodell.werk]]
- [[opencivil.web.fachwerkdaten]]
