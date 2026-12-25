---
erzeugt: d00540487f74
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/holzende.py
> was das Ende eines Holzes mit Stiften gemeinsam hat.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/holzende.py)

## VERANTWORTUNG

Ein Holz, das an Stabdübeln oder Bolzen hängt: die Wahlen, die Zahlen seiner
Abstände und des Holzes, die Form ([[opencivil.verbindungen.arten.holzende#Holzende|Holzende]]) und das Bauteil im
Rechenwerk ([[opencivil.verbindungen.arten.holzende#Holzverbindung|Holzverbindung]]). Womit es verbunden ist, sagen die Arten:
mit Blechen ([[opencivil.verbindungen.arten.holz_an_blech|.holz_an_blech]]) oder mit Laschen ([[opencivil.verbindungen.arten.laschenstoss|.laschenstoss]]).


## DIE KRÄFTE

V, N und M gelten am Gelenk, dem Punkt auf der Achse des Holzes, an dem es
gerechnet ist – im Abstand u vor dem Hirnholz. Bis zu den Stiften wächst
das Moment um V · z; liegen sie neben der Achse, bringt auch N eines. So
verlangt es die Norm: äussere Ausmitten stecken nicht in ihren Werten
(SIA 265:2012, 6.1.1.10).


## DIE FORM

x ab dem Gelenk in das Holz hinein, z ab seiner Achse nach oben. In x folgen
u bis zum Hirnholz, a_3 bis zur ersten Spalte und a_1 je Spalte.


## EINHEITEN

SI-Basis.

## Inhalt

### Abstandswahl

```python
class Abstandswahl(Wahl)
```

Woher die Abstände der Stifte kommen.

- `REGEL = ('regel', beschriftung(T('Regelabstände')), T('Nach Tabelle 20 der SI…`
- `EIGENE = ('eigene', beschriftung(T('Eigene Abstände')), T('Frei, ab den Mindes…`

### Stiftlage

```python
class Stiftlage(Wahl)
```

Wie hoch die Stifte im Holz sitzen.

- `MITTE = ('mitte', beschriftung(T('In der Mitte')), T('Auf halber Höhe des Hol…`
- `EIGENE = ('eigene', beschriftung(T('Eigene Lage')), T('Mit dem Abstand von der…`

### Verstaerkung

```python
class Verstaerkung(Wahl)
```

Was das Holz gegen Aufreissen quer zur Faser hält.

- `KEINE = ('keine', beschriftung(T('Keine')), T('Nur das Holz selbst'))`
- `EIGENE = ('eigene', beschriftung(T('Mit Verstärkung')), T('Etwa Vollgewindesch…`

### anzahlfelder

```python
def anzahlfelder() -> List[Feld]
```

Wie viele Stifte: Reihen und Spalten.

### abstandsfelder

```python
def abstandsfelder(groesse: Stiftgroesse, abstaende: Abstandswahl) -> List[Feld]
```

Die Abstände der Stifte im Holz, nach der Regel fest.

### regelfelder

```python
def regelfelder(regel: Holzabstaende, fest: bool, tabelle: str) -> List[Feld]
```

Dasselbe mit den Abständen `regel` aus `tabelle` – `fest`: niemand gibt eigene ein.

### holzfelder

```python
def holzfelder(lage: Stiftlage, verstaerkung: Verstaerkung) -> List[Feld]
```

Das Holz, wo das Gelenk liegt, und was von den Wahlen dazukommt.

### querschnitt_und

```python
def querschnitt_und(u: Optional[Feld], lage: Stiftlage, verstaerkung: Verstaerkung) -> List[Feld]
```

Breite und Höhe, der Abstand `u` der Art, wo sie einen hat, und was von den Wahlen dazukommt.

### Holzende

```python
@dataclass(frozen=True)
class Holzende
```

Die Masse des Anschlusses in m – womit das Holz verbunden ist, sagt die Art.

- `stift: Stift`
- `bild: Schraubenbild`
- `lagen: Any`
- `b: float`
- `h: float`
- `u: float`
- `a_3: float`
- `a_o: Any` – Von der Oberkante des Holzes zur obersten Reihe – `None`: in der Mitte.
- `quer: bool` – Ob eine Kombination die Ränder oben und unten beansprucht.
- `zug: bool` – Ob eine das Hirnholz beansprucht.
- `verstaerkt: bool`

#### Holzende.gemeinsam

```python
@staticmethod
def gemeinsam(w: SimpleNamespace, zahl: Any) -> Dict[str, Any]
```

Was jede Art gleich liest: aus den Wahlen `w` und je Feld seiner Zahl in SI.

#### Holzende.z

```python
@property
def z(self) -> float
```

Der Hebelarm: vom Gelenk zum Schwerpunkt der Stifte.

#### Holzende.z_stellen

```python
@property
def z_stellen(self) -> int
```

Wie viele Stellen der Hebelarm in mm braucht: mit gerader Zahl Spalten oft einen halben.

#### Holzende.versatz

```python
@property
def versatz(self) -> float
```

Wie weit die Mitte der Stifte über der Achse des Holzes liegt.

#### Holzende.rand_oben

```python
@property
def rand_oben(self) -> float
```

#### Holzende.rand_unten

```python
@property
def rand_unten(self) -> float
```

#### Holzende.mindest

```python
@property
def mindest(self) -> Holzabstaende
```

Die Mindestabstände in mm: ein Rand, den keine Kombination beansprucht, darf kleiner sein.

#### Holzende.abstandstabelle

```python
@property
def abstandstabelle(self) -> str
```

Wo sie stehen.

#### Holzende.zu_klein

```python
def zu_klein(self) -> Dict[str, float]
```

Je Abstand unter seinem Mindestwert diesen Mindestwert, m.

#### Holzende.pruefen

```python
def pruefen(self) -> List[str]
```

Was nicht zusammenpasst, je ein Satz.

#### Holzende.nur_einer

```python
def nur_einer(self) -> List[str]
```

Was ein einzelner Stift nicht kann.

#### Holzende.nicht_geprueft

```python
def nicht_geprueft(self) -> Sequence[str]
```

Was diese Verbindung nicht prüft, je ein Satz.

#### Holzende.holz

```python
def holz(self, holzart: Holzart, **eigen: Any) -> Holzanschluss
```

Der Baustein eines der Hölzer – alle haben dieselben Stifte, und wo `eigen` keine nennt, dieselbe Höhe.

#### Holzende.bausteine

```python
def bausteine(self, holzart: Callable[[str], Holzart]) -> Bausteine
```

Woraus sie besteht – `holzart` je Rolle eines Holzes.

#### Holzende.kraefte

```python
def kraefte(self, k: Verbindungskombination) -> Schnittkraefte
```

V, N und M im Schwerpunkt aller Stifte.

### Holzverbindung

```python
class Holzverbindung(Verbindung)
```

Ein Holz an Stabdübeln oder Bolzen – die Rolle seines Stoffs ist `holz`.

- `WAHLEN = ('groesse', 'abstaende', 'lage', 'verstaerkung', 'quer', 'zug')`
- `MASSE = ('b', 'h', 'reihen', 'spalten', 'a_1', 'a_2', 'a_3')`
- `KRAEFTE = (Kraftspalte(Mathe('V_{Ed}\\ [\\mathrm{kN}]'), lambda w: w.holz.V), K…`
- `NIMMT = ('V', 'N', 'M')`
- `STOSSARTIG = True`
- `groesse: Stiftgroesse`
- `abstaende: Abstandswahl`
- `lage: Stiftlage`
- `verstaerkung: Verstaerkung`
- `feuchteklasse: Feuchteklasse`
- `datenblatt: str`
- `quer: bool`
- `zug: bool`
- `STELLEN_D = 0` – Stellen des Durchmessers in mm.
- `HEBELARM = T('Hebelarm vom Gelenk zu den Stiften')`
- `STEIFIGKEIT = T('Des ganzen Anschlusses, mit der Holzfeuchte – für eine Feder im Ba…`

#### Holzverbindung.beiwerte_anmelden

```python
def beiwerte_anmelden(self) -> None
```

#### Holzverbindung.beiwert_anmelden

```python
def beiwert_anmelden(self, feld: Feld, zahl: float) -> None
```

#### Holzverbindung.holzart

```python
def holzart(self, rolle: str) -> Holzart
```

#### Holzverbindung.fuellen

```python
def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None
```

#### Holzverbindung._hinweise

```python
def _hinweise(self, f: Any) -> List[str]
```

Was auffällt, ohne ein Nachweis zu sein.

#### Holzverbindung.form_schreiben

```python
def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

Die Holzdicken, der Hebelarm, wovon gerechnet wird – und wie steif der Anschluss ist.

#### Holzverbindung.hebelarm_schreiben

```python
def hebelarm_schreiben(self, f: Any, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

Wie weit die Stifte von dort weg sind, wo V, N und M gelten.

#### Holzverbindung.schraeg_schreiben

```python
def schraeg_schreiben(self, K_1: Wert, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> Wert
```

Was vom Verschiebungsmodul bleibt, wo ein Holz schräg liegt: hier alles.

#### Holzverbindung.steifigkeitstabelle

```python
@property
def steifigkeitstabelle(self) -> str
```

Wo es steht.

#### Holzverbindung.lagen_schreiben

```python
def lagen_schreiben(self, f: Any, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

Was verbunden ist, und die Dicken der Hölzer.

#### Holzverbindung.annahme

```python
def annahme(self) -> str
```

Wovon die Rechnung bei Stift und Loch ausgeht.

#### Holzverbindung.je_fuge_schreiben

```python
def je_fuge_schreiben(self, f: Any, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> Wert
```

Das Verschiebungsmodul je Stift und Fuge, längs der Faser.


## Konstanten

- `REFERENZ_AUSMITTE = 'SIA 265:2012, 6.1.1.10'`
- `REFERENZ_FACHWERK = 'SIA 265:2012, 5.3.6.2.2'`
- `TOLERANZ = 1e-09` – Unter diesem Abstand gelten zwei Masse als gleich, m.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wahl]]
- [[opencivil.core.wert]]
- [[opencivil.material.holz]]
- [[opencivil.verbindungen.bausteine]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.gruppe]]
- [[opencivil.verbindungen.mittel.stabduebel]]

## Gebraucht von

- [[opencivil.projekt.verbindung_holz]]
- [[opencivil.verbindungen.arten.aussenbleche]]
- [[opencivil.verbindungen.arten.balkenschuh]]
- [[opencivil.verbindungen.arten.gekreuzt]]
- [[opencivil.verbindungen.arten.genagelt]]
- [[opencivil.verbindungen.arten.holz_an_blech]]
- [[opencivil.verbindungen.arten.holz_bild]]
- [[opencivil.verbindungen.arten.holzauflager]]
- [[opencivil.verbindungen.arten.laschenstoss]]
- [[opencivil.verbindungen.arten.lochblech]]
- [[opencivil.verbindungen.arten.mit_bolzen]]
- [[opencivil.verbindungen.arten.nagelstoss]]
- [[opencivil.verbindungen.arten.nebentraeger]]
- [[opencivil.verbindungen.arten.schlitzblech]]
- [[opencivil.verbindungen.arten.vollgewinde]]
- [[opencivil.verbindungen.arten.winkelverbinder]]
- [[opencivil.web.verbindungsdaten]]

## Formeln aus diesem Modul

- [[Hebelarm am Schlitzblech]] · `Holzverbindung.hebelarm_schreiben`
- [[Verschiebungsmodul eines Anschlusses mit Stabdübeln]] · `Holzverbindung._steifigkeit_schreiben`
- [[Verschiebungsmodul eines Stabdübels, Stahl–Holz]] · `Holzverbindung.je_fuge_schreiben`
- [[Verschiebungsmodul eines Stifts, Holz–Holz]] · `Holzverbindung.je_fuge_schreiben`
