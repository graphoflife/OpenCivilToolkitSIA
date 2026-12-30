---
erzeugt: 60428f03c7af
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/stuetzenknoten.py
> eine Stütze aus Stahl unter allem, was an einem Knoten an ihr hängt.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/stuetzenknoten.py)

## VERANTWORTUNG

Was die Anschlüsse eines Knotens in die Stütze bringen ([[opencivil.verbindungen.stuetzenknoten#Angriff|Angriff]]), was
daraus in ihr von oben nach unten wird ([[opencivil.verbindungen.stuetzenknoten#verlauf|verlauf]]), und was sie an jeder
Stelle trägt ([[opencivil.verbindungen.stuetzenknoten#Stuetze|Stuetze]]). Davon lesen die Nachweise
([[opencivil.verbindungen.nachweise_stahlknoten|.nachweise_stahlknoten]]). Die Verbindungen selbst weisen sich bei sich nach.


## DAS MODELL (SIA 263:2013, 6.6.3.1)

Reines Gleichgewicht. Oben am Knoten kommen N, V und M der Stütze an. Jeder
Anschluss gibt auf seiner Höhe eine waagrechte und eine lotrechte Kraft und
vielleicht ein Moment dazu; ein biegesteifer Träger zwei waagrechte Kräfte, auf
der Höhe seiner Flansche. Zwischen zwei Höhen ändert sich nur M, mit V. Was
unten herauskommt, braucht die Stütze: es ist gerechnet und nicht eingegeben.


## VORZEICHEN

x zeigt in der Ansicht nach rechts, y vom Betrachter weg, z nach oben. In einem
Schnitt gilt, was der obere Teil der Stütze auf den unteren gibt: V nach rechts,
N als Zug positiv, M positiv, wenn es den rechten Flansch zieht. Quer zum Steg
dasselbe mit y: V_y nach hinten, M_z zieht hinten.


## DAS SCHUBFELD (6.6.3)

Zwischen den Flanschen eines biegesteifen Trägers ist V der Schub im Schubfeld,
hier mit der Querkraft der Stütze und den Trägern auf beiden Seiten. Dort zählt
nur der Schub: das Moment fällt in ihm von einem Flansch zum anderen ab, und
geführt ist es darüber und darunter.


## EINHEITEN

SI-Basis.

## Inhalt

### Angriff

```python
class Angriff(NamedTuple)
```

Was an einer Stelle an der Stütze zieht, drückt oder dreht, N und Nm.

- `s: float` – Von der Achse der Stütze weg: nach rechts, bei `quer` nach hinten, m.
- `z: float`
- `H: float` – Waagrecht, in der Richtung von `s`.
- `F: float` – Lotrecht, nach oben.
- `C: float = 0.0` – Ein Moment, das `s` nach oben dreht.
- `quer: bool = False` – Ob es quer zum Steg der Stütze wirkt.

### Schubfeld

```python
class Schubfeld(NamedTuple)
```

Zwischen den Flanschen eines biegesteifen Trägers.

- `unten: float`
- `oben: float`
- `V_bleche: float` – Was Stegbleche dort dazu tragen, N.

### Knotenanschluss

```python
@dataclass(frozen=True)
class Knotenanschluss
```

Wie ein Anschluss an der Stütze zieht, in seinen eigenen Achsen: von ihrer
Fläche weg und nach oben, null auf der Achse des Trägers oder wo die
Systemlinie eines Stabs die Fläche trifft, m.

- `am_steg: Optional[bool]` – Ob er am Steg der Stütze sitzt oder an ihrem Flansch – `None`: beides geht.
- `unten: float`
- `oben: float` – Von wo bis wo er an der Stütze Platz braucht.
- `hebel: float = 0.0` – Wie weit vor der Fläche seine Querkraft angreift.
- `richtung: Tuple[float, float] = (1.0, 0.0)` – Wohin N zeigt: von der Fläche weg und nach oben.
- `z: Optional[float] = None` – Der Hebelarm, wo sein Moment als Kräftepaar durch zwei Flansche geht.
- `V_bleche: float = 0.0`
- `schrauben: Optional['Lochreihe'] = None` – Die im Steg der Stütze – sonst keine.
- `blech: Tuple[float, float] = (0.0, 0.0)` – Von wo bis wo ein Blech an die Stütze geschweisst ist.
- `dicke: float = 0.0` – Die des Blechs, oder die der Flansche eines Trägers, die ohne Rippen auf den Steg der Stütze drücken.
- `endet: bool = False` – Ob er mit einer Stütze rechnet, die über ihm endet.

#### Knotenanschluss.angriffe

```python
def angriffe(self, seite: 'Seite', flaeche: float, hoehe: float, V: float, N: float, M: float) -> Tuple[Angriff, ...]
```

Was er in die Stütze bringt, deren Fläche `flaeche` neben ihrer Achse
liegt. V drückt sie nach unten, N zieht an ihr, M zieht unten.

#### Knotenanschluss.blechkraft

```python
def blechkraft(self, seite: 'Seite', V: float, N: float, M: float) -> 'Blechkraft'
```

Was sein Blech in die Mitte seiner Naht bringt. Am Steg ohne den Hebel der
Querkraft: er ist weich und dreht mit, das Gelenk liegt dort an der Naht.

#### Knotenanschluss.druckstellen

```python
def druckstellen(self, name: str, seite: 'Seite', hoehe: float, N: float, M: float) -> List['Druckstelle']
```

Wo die Flansche eines biegesteifen Trägers ohne Rippen drücken.

### Seite

```python
class Seite(Wahl)
```

An welcher Seite der Stütze ein Anschluss sitzt, wie man in der Ansicht auf ihren Steg schaut.

- `LINKS = ('links', beschriftung(T('Links')), T('Am linken Flansch der Stütze'))`
- `RECHTS = ('rechts', beschriftung(T('Rechts')), T('Am rechten Flansch der Stütz…`
- `VORN = ('vorn', beschriftung(T('Vorn')), T('Am Steg der Stütze, zum Betracht…`
- `HINTEN = ('hinten', beschriftung(T('Hinten')), T('Am Steg der Stütze, vom Betr…`

#### Seite.am_steg

```python
@property
def am_steg(self) -> bool
```

#### Seite.richtung

```python
@property
def richtung(self) -> float
```

Nach rechts und nach hinten positiv.

### Schnitt

```python
class Schnitt(NamedTuple)
```

Ein waagrechter Schnitt durch die Stütze gleich über oder unter einer Höhe.

- `z: float`
- `darunter: bool`
- `N: float`
- `V: float`
- `M: float`
- `V_y: float = 0.0`
- `M_z: float = 0.0`
- `feld: Optional[Schubfeld] = None` – In welchem Schubfeld er liegt – ausserhalb keines.

### verlauf

```python
def verlauf(angriffe: Sequence[Angriff], felder: Sequence[Schubfeld], N: float, V: float, M: float) -> Tuple[Schnitt, ...]
```

Die Schnitte von oben nach unten: auf jeder Höhe, auf der etwas angreift,
einer gleich darüber und einer gleich darunter. `N`, `V` und `M`
gelten gleich über der obersten.

### _feld

```python
def _feld(felder: Sequence[Schubfeld], unten: float, oben: float) -> Optional[Schubfeld]
```

Das Schubfeld, in dem der ganze Abschnitt von `unten` bis `oben` liegt. Liegt er
in zweien, von links und von rechts, ist es derselbe Steg mit denselben Blechen: sie
zählen einmal, auch wenn nur der eine Anschluss sie nennt.

### Ausgenuetzt

```python
@dataclass(frozen=True)
class Ausgenuetzt
```

Ein Schnitt unter N und M, und was ihm gegenübersteht.

- `schnitt: Schnitt`
- `klasse: int`
- `fall: wd.Fall` – Woraus die Klasse kommt.
- `N_Rd: float`
- `M_Rd: float` – Um die starke Achse, ohne Querkraft.
- `M_z_Rd: float`
- `M_V: float` – Dasselbe neben einer grossen Querkraft (43) – sonst `M_Rd`.
- `M_z_V: float`
- `M_N: Optional[float]` – Neben N allein (45) – `None`, wo linear zusammengezählt wird, (44).

#### Ausgenuetzt.n

```python
@property
def n(self) -> float
```

#### Ausgenuetzt.eta

```python
@property
def eta(self) -> float
```

Die Ausnützung: an ihr misst sich, welcher Schnitt massgebend ist.

### als_querschnitt

```python
def als_querschnitt(profil: Profil, stoff: object) -> Stahlquerschnitt
```

Ein Profil allein als Querschnitt, in mm.

### Stuetze

```python
@dataclass(frozen=True)
class Stuetze
```

Das Profil der Stütze mit seinen Widerständen, N und m.

- `profil: Profil`
- `stahl: Stahlquerschnitt`
- `f_yd: float`
- `eps: float` – `ε = √(235/f_y)`.
- `V_Rd: float` – Der Steg auf Schub.
- `V_y_Rd: float` – Die Flansche auf Schub, quer zum Steg.

#### Stuetze.aus

```python
@classmethod
def aus(cls, profil: Profil, stoff: object, *, f_yd: float, eps: float, V_Rd: float, V_y_Rd: float) -> 'Stuetze'
```

#### Stuetze.A

```python
@property
def A(self) -> float
```

#### Stuetze.a

```python
@property
def a(self) -> float
```

Der Anteil des Stegs an der Fläche (5.1.6.2), höchstens die Hälfte.

#### Stuetze.xi

```python
@property
def xi(self) -> float
```

#### Stuetze.W_y

```python
@property
def W_y(self) -> float
```

Das elastische Widerstandsmoment um die starke Achse.

#### Stuetze.laengs

```python
def laengs(self, s: Schnitt, seite: Optional[Seite]=None) -> float
```

Die Längsspannung aus N und M als Teil von f_yd, höchstens eins: der
Druck am Flansch `seite`, ohne sie die grösste im Profil.

#### Stuetze.M_flansche

```python
def M_flansche(self) -> float
```

Was die Flansche allein tragen, der erste Teil von (43).

#### Stuetze.M_steg

```python
def M_steg(self) -> float
```

Was der Steg dazu trägt, der zweite Teil von (43) ohne Querkraft.

#### Stuetze.schub

```python
def schub(self, s: Schnitt) -> float
```

Was der Steg in diesem Schnitt auf Schub trägt, im Schubfeld mit seinen Blechen.

#### Stuetze.ausgenuetzt

```python
def ausgenuetzt(self, s: Schnitt) -> Ausgenuetzt
```

Ein Schnitt unter N, M_y und M_z – siehe [[opencivil.verbindungen.nachweise_stahlknoten|.nachweise_stahlknoten]].

### Lochreihe

```python
@dataclass(frozen=True)
class Lochreihe
```

Die Schrauben eines Anschlusses im Steg der Stütze, in zwei Spalten.

- `schraube: Schraube`
- `bild: Schraubenbild` – Die einer Kraft: alle zusammen, oder die eines von zwei Winkeln.
- `gruppen: int`
- `w: float` – Zwischen den Spalten.
- `oben: float` – Wo die oberste sitzt.
- `steg: Lochblech` – Der Steg der Stütze, wie er an ihnen reissen kann.
- `kraefte: Callable[[float, float, float], Schnittkraefte]` – Aus V, N und M des Anschlusses, was ein Bild davon bekommt.

#### Lochreihe.passt_zu

```python
def passt_zu(self, andere: 'Lochreihe', versatz: float) -> bool
```

Ob dieselben Schrauben beide halten, `andere` um `versatz` höher.

### Stegpaar

```python
@dataclass(frozen=True)
class Stegpaar
```

Zwei Anschlüsse, die von vorn und hinten am selben Stück des Stegs sitzen.

- `namen: Tuple[str, str]`
- `t: float` – Die Dicke des Stegs.
- `schrauben: Optional[Tuple[Lochreihe, Lochreihe]] = None` – Wo dieselben Schrauben beide halten.
- `hoehe: float = 0.0` – Wo beide geschweisst sind, die Höhe des kürzeren Blechs – sonst null.

### Blechstelle

```python
class Blechstelle(NamedTuple)
```

Ein Blech, längs an die Stütze geschweisst.

- `name: str`
- `seite: Seite`
- `unten: float`
- `oben: float`
- `t: float`
- `ueber: float` – Wie weit der Steg hinter dem Flansch über seine beiden Enden hinaus mitträgt.
- `vom_ende: float` – Wie weit seine Mitte unter dem Ende der Stütze liegt – geht sie weiter, unendlich.

#### Blechstelle.l

```python
@property
def l(self) -> float
```

#### Blechstelle.b

```python
@property
def b(self) -> float
```

Auf dieser Länge trägt der Steg hinter dem Flansch.

### Blechkraft

```python
class Blechkraft(NamedTuple)
```

Was ein Blech an der Stütze zieht: `H` von ihr weg, `V` längs, `M` zieht oben.

- `H: float`
- `V: float`
- `M: float`

#### Blechkraft.druck

```python
def druck(self, b: float) -> float
```

Der grösste Druck auf die Länge `b`, als wäre er überall so gross.

### Druckstelle

```python
class Druckstelle(NamedTuple)
```

Wo ein Anschluss auf einen Flansch der Stütze drückt.

- `name: str`
- `seite: Seite`
- `z: float`
- `s: float` – Auf welcher Länge.
- `F: float`

#### Druckstelle.trifft

```python
def trifft(self, andere: 'Druckstelle', t_f: float) -> bool
```

Ob beide denselben Steg drücken, von links und von rechts: ihre Breiten nach (14) überdecken sich.

### Stegzug

```python
@dataclass(frozen=True)
class Stegzug
```

Bleche am Steg der Stütze, die ihn zusammen nach derselben Seite biegen.

- `stellen: Tuple[Blechstelle, ...]`
- `kraefte: Tuple[Blechkraft, ...]`

#### Stegzug.l

```python
@property
def l(self) -> float
```

Auf welcher Länge sie zusammen an ihm sitzen.

### stegzuege

```python
def stegzuege(stellen: Sequence[Tuple[Blechstelle, Blechkraft]], breite: float) -> List[Stegzug]
```

Was am Steg miteinander biegt: nach derselben Seite, und so nah, dass sich
ihre Fliesslinien berühren können. `breite` ist die des Stegs.

### Knotenbausteine

```python
@dataclass(frozen=True)
class Knotenbausteine
```

Woraus die Nachweise eines Knotens rechnen.

- `stuetze: Stuetze`
- `felder: Tuple[Schubfeld, ...]`
- `paare: Tuple[Stegpaar, ...]`
- `bleche: Tuple[Blechstelle, ...] = ()`
- `ende: float = math.inf` – Wo die Stütze aufhört – geht sie weiter, unendlich.

### Knotenwirkung

```python
@dataclass(frozen=True)
class Knotenwirkung
```

Was eine Kombination in der Stütze bewirkt.

- `angriffe: Tuple[Tuple[str, Angriff], ...]` – Was von welchem Anschluss kommt.
- `schnitte: Tuple[Schnitt, ...]`
- `paare: Tuple[Tuple[Schnittkraefte, Schnittkraefte], ...]` – Je Stegpaar, was die zwei Anschlüsse dort übertragen.
- `bleche: Tuple[Blechkraft, ...] = ()` – Je Blechstelle.
- `druck: Tuple[Druckstelle, ...] = ()` – Wo auf die Flansche der Stütze gedrückt wird.

#### Knotenwirkung.neben

```python
def neben(self, unten: float, oben: float) -> Tuple[Schnitt, ...]
```

Die Schnitte zwischen zwei Höhen, und der nächste darüber und darunter.

#### Knotenwirkung.ausserhalb

```python
@property
def ausserhalb(self) -> Tuple[Schnitt, ...]
```

Wo N und M zählen: ausserhalb der Schubfelder.

#### Knotenwirkung.oben

```python
@property
def oben(self) -> Schnitt
```

#### Knotenwirkung.unten

```python
@property
def unten(self) -> Schnitt
```

#### Knotenwirkung.V

```python
@property
def V(self) -> float
```

Der grösste Schub im Steg.

#### Knotenwirkung.M

```python
@property
def M(self) -> float
```

Das grösste Moment um die starke Achse, ausserhalb der Schubfelder.


## Konstanten

- `GLEICH = 1e-06` – Höhen, die sich um weniger unterscheiden, sind dieselbe, m.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.querschnitt.analyse]]
- [[opencivil.querschnitt.biegung]]
- [[opencivil.querschnitt.zugseite]]
- [[opencivil.stahlbau.querschnitt]]
- [[opencivil.stahlbau.widerstand]]
- [[opencivil.stahlprofile.lage]]
- [[opencivil.stahlprofile.tabelle]]
- [[opencivil.verbindungen.bausteine]]
- [[opencivil.verbindungen.gruppe]]
- [[opencivil.verbindungen.mittel.schraube]]

## Gebraucht von

- [[opencivil.projekt.aufbau.stahlknoten]]
- [[opencivil.projekt.verbindung_stahl]]
- [[opencivil.verbindungen.arten.blechform]]
- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.arten.knotenblech]]
- [[opencivil.verbindungen.arten.rahmenknoten]]
- [[opencivil.verbindungen.arten.rohr]]
- [[opencivil.verbindungen.arten.stahlknoten]]
- [[opencivil.verbindungen.arten.stahlknoten_bild]]
- [[opencivil.verbindungen.arten.stirnplatte]]
- [[opencivil.verbindungen.arten.winkelanschluss]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.frei.teile]]
- [[opencivil.verbindungen.fusskraefte]]
- [[opencivil.verbindungen.nachweise_einleitung]]
- [[opencivil.verbindungen.nachweise_stahlknoten]]
- [[opencivil.web.verbindungsdaten]]
