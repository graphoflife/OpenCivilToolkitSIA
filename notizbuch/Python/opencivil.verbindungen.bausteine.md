---
erzeugt: fe52b74a1bdb
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/bausteine.py
> woraus eine Verbindung für ihre Nachweise besteht.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/bausteine.py)

## VERANTWORTUNG

Schraubengruppe, gelochtes Blech, Blechschnitt, Kehlnaht, Steg und das Holz
mit seinen Stiften, je mit dem, was ein Nachweis davon liest. Die Art einer
Verbindung ([[opencivil.verbindungen.arten|.arten]]) stellt sie zusammen; die Nachweise
([[opencivil.verbindungen.nachweise|.nachweise]], [[opencivil.verbindungen.nachweise_holz|.nachweise_holz]]) kennen nur sie, nie die Art.


## DAS REISSEN EINES BLECHS

Ein Blech reisst entlang einer Linie ([[opencivil.verbindungen.bausteine#Linie|Linie]]): ihre Länge, weniger
die Löcher darauf. Ein Riss ([[opencivil.verbindungen.bausteine#Riss|Riss]]) hat eine Linie auf Zug, eine auf
Schub oder beide – der Block, der ausreisst (SIA 263:2013, 5.1.2 und 6.2.4).


## EINHEITEN

SI-Basis. `stahl` ist die Rolle eines Stahls in der Verbindung («blech»):
so heissen seine Kennwerte in den Eingaben, `f_u_blech`.

## Inhalt

### Linie

```python
class Linie(NamedTuple)
```

Eine Risslinie: ihre Länge und wie viele Löcher darauf liegen, auch halbe.

- `laenge: float`
- `loecher: float`

#### Linie.netto

```python
def netto(self, d_0: float) -> float
```

### Riss

```python
@dataclass(frozen=True)
class Riss
```

Eine Art, wie ein Blech reisst, unter V oder unter N.

- `kurz: str` – Der Index am Widerstand.
- `titel: str`
- `quer: bool` – Unter der Querkraft V – sonst unter der Zugkraft N.
- `zug: Optional[Linie] = None`
- `schub: Optional[Linie] = None`
- `voll: Optional[float] = None` – Statt eines Risses die ganze Fläche, m²: sie fliesst (SIA 263:2013, 5.1.2.1).

### Lochblech

```python
@dataclass(frozen=True)
class Lochblech
```

Ein Blech, durch das die Schrauben gehen.

- `name: str`
- `index: str`
- `stahl: str`
- `t: float`
- `rand_x: Optional[float]` – Vom Loch zum Rand längs N – `None`, wo keiner ist.
- `rand_z: Optional[float]` – Vom Loch zum Rand längs V.
- `risse: Tuple[Riss, ...]`
- `hoehe: Optional[float] = None` – Die Höhe, wo das Blech in der Lochreihe auch das Moment der Schrauben trägt.
- `anzahl: int = 1` – Wie viele gleiche nebeneinander liegen: jedes bekommt seinen Teil der Kraft.
- `teil: str = ''` – Wie dieser Teil heisst, wo die anderen Bleche anders aussehen.
- `raster: Optional[float] = None` – Der Abstand der Löcher in beiden Richtungen, wo es überall welche hat: ein Lochblech.

#### Lochblech.lochhoehen

```python
def lochhoehen(self, bild: Schraubenbild, d_0: float) -> List[float]
```

Die Löcher in der Lochreihe, je über der Mitte des Blechs: die der
Schrauben, in einem Lochblech auch alle ohne eine.

### risse_am_ende

```python
def risse_am_ende(bild: Schraubenbild, e: float, hoehe: float, scherlinie: float, raster: Optional[float]=None) -> Tuple[Riss, ...]
```

Wie ein Blech am Ende reisst, durch das die Schrauben `bild` gehen:
unter V durch die Lochreihe über seine `hoehe` oder als Block mit der
`scherlinie`, unter N als Block. `e` ist der Rand hinter der letzten
Spalte. In einem Lochblech, mit einem `raster`, hat jede Linie überall
Löcher, auch auf Abscheren.

### Schraubengruppe

```python
@dataclass(frozen=True)
class Schraubengruppe
```

Schrauben oder Stifte im Holz, die zusammen eine Kraft übertragen, und die Bleche daran.

- `schraube: Union[Schraube, Stift]`
- `bild: Schraubenbild`
- `bleche: Tuple[Lochblech, ...]`
- `fugen: int = 1` – In wie vielen Fugen jede Schraube abschert.
- `ort: str = ''` – Wo sie sitzen – nur, wo eine Verbindung mehrere Gruppen hat.
- `quer: bool = False` – Ob sie an einer Fläche quer zum Stab sitzen: ihre Richtungen heissen dann waagrecht und lotrecht.

### Blechschnitt

```python
@dataclass(frozen=True)
class Blechschnitt
```

Ein voller Schnitt durch ein Blech, unter N, V und M in seiner Ebene.

- `stahl: str`
- `t: float`
- `hoehe: float`
- `ort: str = ''` – Wo er liegt – nur, wo eine Verbindung mehrere hat.
- `zeichen: str = 'h_p'` – Wie seine Höhe in der Herleitung heisst.
- `knickt: bool = True` – Ob das Blech hier unter Druck ausknicken kann – nicht im Steg gleich neben einer Naht.
- `loecher: Optional[Tuple[float, float]] = None` – Ein Lochblech: Durchmesser und Abstand seiner Löcher.

### Knickstreifen

```python
@dataclass(frozen=True)
class Knickstreifen
```

Was von einem Knotenblech unter Druck knicken kann.

- `t: float`
- `b: float` – Die Breite am Anfang des Stabs, auf die sich die Kraft ausbreitet.
- `frei: float` – Von der Naht bis dorthin, wo der Stab das Blech hält, in seiner Achse.
- `mittig: bool = True` – Ob der Stab das Blech beidseits fasst.

### Nahtpaar

```python
@dataclass(frozen=True)
class Nahtpaar
```

Zwei Kehlnähte, beidseits eines Blechs, über die `laenge`.

- `a: float`
- `laenge: float`
- `staehle: Tuple[str, ...]` – Die Stähle, die sie verbindet: der schwächere zählt.

### Steg

```python
@dataclass(frozen=True)
class Steg
```

Der Steg, auf den ein Blech geschweisst ist, über dessen `hoehe`.

- `stahl: str`
- `t: float`
- `hoehe: float`

### Restquerschnitt

```python
@dataclass(frozen=True)
class Restquerschnitt
```

Was am Ende einer Ausklinkung vom Träger übrig ist: der Steg über
`h_w`, ohne `b` und `t_f` allein, sonst mit dem unteren Flansch.

- `stahl: str`
- `t_w: float`
- `h_w: float`
- `b: float`
- `t_f: float`
- `hebel: float` – Von der Auflagerkraft bis an sein Ende.
- `oben: float` – Seine Oberkante über der Achse des Trägers.

### kraftrichtung

```python
def kraftrichtung(k: Schraubenkraft) -> float
```

Die Richtung der Kraft eines Stifts, vom Stab aus nach oben gedreht, 0 bis 180 Grad.

### Holzanschluss

```python
@dataclass(frozen=True)
class Holzanschluss
```

Ein Holz mit seinen Stabdübeln oder Bolzen, an Blechen oder an einem
anderen Holz: sein Ende, oder eines, das unter `winkel` durchläuft.
Schlitze gehen über die ganze Höhe.

- `stift: Stift`
- `bild: Schraubenbild`
- `dicke: float` – Quer durch das Holz, ohne die Schlitze.
- `h: float`
- `versatz: float` – Wie weit die Mitte der Stifte über der Achse des Holzes liegt.
- `a_3: float` – Von der vordersten Spalte bis zum Hirnholz – ohne Bedeutung, wo es durchläuft.
- `laubholz: bool`
- `brettschicht: bool`
- `verstaerkt: bool` – Ob eine Verstärkung den Querzug aufnimmt.
- `geschlitzt: bool = False`
- `rolle: str = 'holz'` – Die Rolle seines Stoffs: so heissen seine Kennwerte in den Eingaben.
- `ort: str = ''` – Wie es heisst, als Satzteil – leer, wo die Verbindung nur eines hat.
- `anteil: float = 1.0` – Welchen Teil der Kräfte es bekommt, wo mehrere gleiche liegen.
- `gegenueber: bool = False` – Ob es von der anderen Seite des Stosses her kommt.
- `ausmitte: float = 0.0` – Wie weit neben seiner Achse, quer zur Ebene der Kräfte, sie angreifen, m.
- `weiter: float = 0.0` – Wie weit es hinter der letzten Spalte noch zur Verbindung gehört, m: eine Lasche bis zur Mitte des Stosses.
- `eindringung: Optional[float] = None` – Wie tief Nägel von jeder Seite her darin stecken, m – `None`: es sind Stifte, die durchgehen.
- `seiten: int = 2` – Von wie vielen Seiten her Nägel darin stecken: in einer Lasche von einer.
- `winkel: Optional[float] = None` – Läuft es durch: unter welchem Winkel zum Holz, das hier endet, Grad.
- `hoehe: str = 'h'` – Das Feld seiner Höhe.

#### Holzanschluss.laeuft_durch

```python
@property
def laeuft_durch(self) -> bool
```

#### Holzanschluss.stiftkraefte

```python
def stiftkraefte(self, s: Schnittkraefte) -> List[Schraubenkraft]
```

Was die Stifte von ihm bekommen, wenn sie zusammen `s` übertragen, je
mit ihrem Ort: x längs seiner Faser, z über seiner Achse. Ein
durchlaufendes Holz hält dagegen und hat eigene Achsen.

#### Holzanschluss.zur_faser

```python
def zur_faser(self, k: Schraubenkraft) -> float
```

Der spitze Winkel zwischen der Kraft eines Stifts und seiner Faser, Grad.

#### Holzanschluss.reihe

```python
@property
def reihe(self) -> Tuple[int, float, str]
```

Wie viele Stifte in ihm hintereinander stehen, ihr Abstand und dessen
Feld. Läuft es schräg, zählt die Richtung des Rasters, die seiner Faser
näher liegt (nach Vorgabe, nicht nachgeschlagen).

#### Holzanschluss.kraefte

```python
def kraefte(self, s: Schnittkraefte) -> Schnittkraefte
```

Was von den Kräften `s` im Schwerpunkt der Stifte auf dieses Holz
kommt, von seinem eigenen Hirnholz aus gesehen: von gegenüber zeigt V
in die andere Richtung, M und N bleiben.

#### Holzanschluss.hoehen

```python
@property
def hoehen(self) -> List[float]
```

Die Lage der Reihen über der Achse des Holzes, von oben nach unten.

#### Holzanschluss.raender

```python
@property
def raender(self) -> Tuple[float, float]
```

Von der obersten Reihe zum oberen Rand und von der untersten zum unteren.

#### Holzanschluss.A_net

```python
@property
def A_net(self) -> float
```

Ohne die Schlitze und ohne die Löcher einer Spalte.

#### Holzanschluss.schwerpunkt

```python
@property
def schwerpunkt(self) -> float
```

Wie weit der Schwerpunkt des Restquerschnitts über der Achse des Holzes liegt.

#### Holzanschluss.W_net

```python
@property
def W_net(self) -> float
```

Das Widerstandsmoment des Restquerschnitts, an seiner weitesten Faser.

#### Holzanschluss.W_quer

```python
@property
def W_quer(self) -> float
```

Das Widerstandsmoment des Restquerschnitts um die andere Achse, durch seine Dicke.

#### Holzanschluss.schnitte

```python
def schnitte(self, s: Schnittkraefte) -> List[Schnittkraefte]
```

Was im Holz selbst wirkt, je gleich hinter einer Spalte, vom Hirnholz
her: bis dahin haben die Stifte ihre Kräfte abgegeben – und am Ende
von [[opencivil.verbindungen.bausteine#Holzanschluss|weiter]], wo V das Moment noch ändert. Aus den Kräften `s`
im Schwerpunkt der Stifte, M um die Achse des Holzes.

### Stiftanschluss

```python
@dataclass(frozen=True)
class Stiftanschluss
```

Stabdübel oder Bolzen durch ein Holz und Bleche, oder durch mehrere Hölzer.

- `stift: Stift`
- `bild: Schraubenbild`
- `lagen: Any` – Wie die Teile aufeinander folgen ([[opencivil.verbindungen.mittel.stabduebel|.mittel.stabduebel]]).
- `hoelzer: Tuple[Holzanschluss, ...]` – In der Folge der Lagen, das Seitenholz zuerst.

### Wirkung

```python
class Wirkung(NamedTuple)
```

Was eine Kombination bewirkt: in den Schrauben, an der Naht oder wo der
Träger ohne Naht weitergeht, und in jedem Schnitt der Bleche – von mehreren
gleichen Blechen im am stärksten belasteten –, und, wo Stifte in einem
Holz stecken, in ihnen allen zusammen.

- `schrauben: Tuple[Schnittkraefte, ...]` – Je [[opencivil.verbindungen.bausteine#Bausteine|Bausteine.gruppen]], in derselben Folge – wo keine sind, am Ende des Stabs.
- `naht: Schnittkraefte`
- `schnitte: Tuple[Schnittkraefte, ...]` – Je [[opencivil.verbindungen.bausteine#Bausteine|Bausteine.schnitte]], in derselben Folge.
- `holz: Optional[Schnittkraefte] = None`

### am_gelenk

```python
def am_gelenk(schrauben: Schnittkraefte, naht: Schnittkraefte) -> Tuple[Schnittkraefte, ...]
```

Was im einen Schnitt eines Blechs zählt: das grössere Moment, je nachdem, wo das Gelenk liegt.

### Bausteine

```python
@dataclass(frozen=True)
class Bausteine
```

Die Bausteine einer Verbindung – was es an ihr nicht gibt, ist `None`.

- `gruppen: Tuple[Schraubengruppe, ...]` – Meist eine; ein Winkelanschluss hat eine am Träger und eine am tragenden Bauteil.
- `schnitte: Tuple[Blechschnitt, ...]`
- `naht: Optional[Nahtpaar] = None`
- `steg: Optional[Steg] = None`
- `stifte: Optional[Stiftanschluss] = None`
- `rest: Optional[Restquerschnitt] = None`
- `rohr: Optional[Rohrschlitz] = None`
- `knickstreifen: Optional[Knickstreifen] = None`

#### Bausteine.bild

```python
@property
def bild(self) -> Schraubenbild
```

Wie die Stifte im Holz stehen, sonst die Schrauben der ersten Gruppe.


## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.verbindungen.gruppe]]
- [[opencivil.verbindungen.mittel.schraube]]
- [[opencivil.verbindungen.mittel.stabduebel]]
- [[opencivil.verbindungen.rohrschlitz]]

## Gebraucht von

- [[opencivil.verbindungen.ankerplatte]]
- [[opencivil.verbindungen.arten.ankerplatte]]
- [[opencivil.verbindungen.arten.blechform]]
- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.arten.gekreuzt]]
- [[opencivil.verbindungen.arten.holz_an_blech]]
- [[opencivil.verbindungen.arten.holzende]]
- [[opencivil.verbindungen.arten.knotenblech]]
- [[opencivil.verbindungen.arten.laschenstoss]]
- [[opencivil.verbindungen.arten.nagelstoss]]
- [[opencivil.verbindungen.arten.profilstoss]]
- [[opencivil.verbindungen.arten.rahmenknoten]]
- [[opencivil.verbindungen.arten.rohr]]
- [[opencivil.verbindungen.arten.stirnplatte]]
- [[opencivil.verbindungen.arten.traegerende]]
- [[opencivil.verbindungen.arten.winkelanschluss]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.knoten]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.nachweise_holz]]
- [[opencivil.verbindungen.nachweise_nagel]]
- [[opencivil.verbindungen.stoss]]
- [[opencivil.verbindungen.stuetzenknoten]]
