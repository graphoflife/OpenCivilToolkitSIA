---
erzeugt: 5b6077c4a33f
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

### risse_am_ende

```python
def risse_am_ende(bild: Schraubenbild, e: float, hoehe: float, scherlinie: float) -> Tuple[Riss, ...]
```

Wie ein Blech am Ende reisst, durch das die Schrauben `bild` gehen:
unter V durch die Lochreihe über seine `hoehe` oder als Block mit der
`scherlinie`, unter N als Block. `e` ist der Rand hinter der letzten
Spalte.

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

### Holzanschluss

```python
@dataclass(frozen=True)
class Holzanschluss
```

Das Ende eines Holzes zwischen oder um seine Bleche, mit seinen Stabdübeln
oder Bolzen. Schlitze gehen über die ganze Höhe.

- `stift: Stift`
- `bild: Schraubenbild`
- `lagen: Union[Holzlagen, Aussenlagen]`
- `h: float`
- `versatz: float` – Wie weit die Mitte der Stifte über der Achse des Holzes liegt.
- `a_3: float` – Von der vordersten Spalte bis zum Hirnholz.
- `laubholz: bool`
- `brettschicht: bool`
- `verstaerkt: bool` – Ob eine Verstärkung den Querzug aufnimmt.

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

#### Holzanschluss.schnitte

```python
def schnitte(self, s: Schnittkraefte) -> List[Schnittkraefte]
```

Was im Holz selbst wirkt, je gleich hinter einer Spalte, vom Hirnholz
her: bis dahin haben die Stifte ihre Kräfte abgegeben. Aus den
Kräften `s` im Schwerpunkt der Stifte, M um die Achse des Holzes.

### Wirkung

```python
class Wirkung(NamedTuple)
```

Was eine Kombination bewirkt: in den Schrauben, an der Naht oder wo der
Träger ohne Naht weitergeht, und in jedem Schnitt der Bleche – von mehreren
gleichen Blechen im am stärksten belasteten –, und, wo Stifte in einem
Holz stecken, in ihnen allen zusammen.

- `schrauben: Tuple[Schnittkraefte, ...]` – Je [[opencivil.verbindungen.bausteine#Bausteine|Bausteine.gruppen]], in derselben Folge.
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
- `holz: Optional[Holzanschluss] = None`
- `rest: Optional[Restquerschnitt] = None`


## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.verbindungen.gruppe]]
- [[opencivil.verbindungen.mittel.schraube]]
- [[opencivil.verbindungen.mittel.stabduebel]]

## Gebraucht von

- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.arten.holzende]]
- [[opencivil.verbindungen.arten.knotenblech]]
- [[opencivil.verbindungen.arten.stirnplatte]]
- [[opencivil.verbindungen.arten.traegerende]]
- [[opencivil.verbindungen.arten.winkelanschluss]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.nachweise_holz]]
