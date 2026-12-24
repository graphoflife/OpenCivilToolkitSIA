---
erzeugt: 86f9a060947f
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/holzende.py
> was das Ende eines Holzes mit Stiften gemeinsam hat.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/holzende.py)

## VERANTWORTUNG

Ein Holz, das Stabdübel oder Bolzen an Bleche hängen: die Wahlen, die Zahlen
seiner Abstände und des Holzes, die Form ohne die Lage der Bleche
([[opencivil.verbindungen.arten.holzende#Holzende|Holzende]]) und das Bauteil im Rechenwerk
([[opencivil.verbindungen.arten.holzende#Holzverbindung|Holzverbindung]]). Wo die Bleche liegen, sagt die Art: in Schlitzen
([[opencivil.verbindungen.arten.schlitzblech|.schlitzblech]]) oder aussen ([[opencivil.verbindungen.arten.aussenbleche|.aussenbleche]]).


## DIE KRÄFTE

V, N und M gelten am Gelenk, dem Punkt auf der Achse des Holzes, an dem es
gerechnet ist – im Abstand u vor dem Hirnholz. Bis zu den Stiften wächst
das Moment um V · z; liegen sie neben der Achse, bringt auch N eines. So
verlangt es die Norm: äussere Ausmitten stecken nicht in ihren Werten
(SIA 265:2012, 6.1.1.10).


## DIE FORM

x ab dem Gelenk in das Holz hinein, z ab seiner Achse nach oben. In x folgen
u bis zum Hirnholz, a_3 bis zur ersten Spalte, a_1 je Spalte und e_x bis zum
Ende der Bleche.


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

### holzfelder

```python
def holzfelder(lage: Stiftlage, verstaerkung: Verstaerkung) -> List[Feld]
```

Das Holz, wo das Gelenk liegt, und was von den Wahlen dazukommt.

### randfelder

```python
def randfelder() -> List[Feld]
```

Die Ränder der Bleche.

### Holzende

```python
@dataclass(frozen=True)
class Holzende
```

Die Masse des Anschlusses in m – wo die Bleche liegen, sagt die Art.

- `stift: Stift`
- `bild: Schraubenbild`
- `lagen: Any`
- `b: float`
- `h: float`
- `u: float`
- `a_3: float`
- `t: float`
- `e_x: float`
- `e_z: float`
- `a_o: Any` – Von der Oberkante des Holzes zur obersten Reihe – `None`: in der Mitte.
- `quer: bool` – Ob eine Kombination die Ränder oben und unten beansprucht.
- `zug: bool` – Ob eine das Hirnholz beansprucht.
- `verstaerkt: bool`
- `BLECH: ClassVar[str] = ''` – Wie ein Blech in den Nachweisen heisst.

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

#### Holzende.h_p

```python
@property
def h_p(self) -> float
```

Die Höhe der Bleche.

#### Holzende.blech_x

```python
@property
def blech_x(self) -> List[float]
```

Die Mitte jedes Blechs in der Breite des Holzes, ab seiner Mitte.

#### Holzende.zu_klein

```python
def zu_klein(self) -> Dict[str, float]
```

Je Abstand unter seinem Mindestwert diesen Mindestwert, m. Ein Rand,
den keine Kombination beansprucht, darf kleiner sein (Tabelle 20).

#### Holzende.pruefen

```python
def pruefen(self) -> List[str]
```

Was nicht zusammenpasst, je ein Satz.

#### Holzende.nicht_geprueft

```python
def nicht_geprueft(self) -> Sequence[str]
```

Was diese Verbindung nicht prüft, je ein Satz.

#### Holzende.bausteine

```python
def bausteine(self, holzart: Holzart) -> Bausteine
```

#### Holzende.kraefte

```python
def kraefte(self, k: Verbindungskombination) -> Schnittkraefte
```

V, N und M im Schwerpunkt aller Stifte.

#### Holzende.wirkung

```python
def wirkung(self, k: Verbindungskombination, je_blech: float) -> Wirkung
```

Dasselbe, und was davon das Blech mit dem Anteil `je_blech` bekommt:
in seinen Löchern und am Gelenk.

### Holzverbindung

```python
class Holzverbindung(Verbindung)
```

Ein Holz an Blechen – `stoffe` je Rolle: `holz` und `blech`.

- `WAHLEN = ('groesse', 'abstaende', 'lage', 'verstaerkung', 'quer', 'zug')`
- `MASSE = ('b', 'h', 'reihen', 'spalten', 'a_1', 'a_2', 'a_3', 't')`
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
@property
def holzart(self) -> Holzart
```

#### Holzverbindung.fuellen

```python
def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None
```

#### Holzverbindung._hinweise

```python
def _hinweise(self, f: Holzende) -> List[str]
```

Was auffällt, ohne ein Nachweis zu sein.

#### Holzverbindung.form_schreiben

```python
def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

Die Holzdicken, der Hebelarm, wovon gerechnet wird – und wie steif der Anschluss ist.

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


## Konstanten

- `REFERENZ_AUSMITTE = 'SIA 265:2012, 6.1.1.10'`
- `REFERENZ_FACHWERK = 'SIA 265:2012, 5.3.6.2.2'`
- `BLECHRAND = 1.4` – So viele Lochdurchmesser bis zum Rand des Blechs, mindestens (nach Vorgabe, wie bei den Schrauben des Stahlbaus).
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
- [[opencivil.material.holz]]
- [[opencivil.verbindungen.bausteine]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.gruppe]]
- [[opencivil.verbindungen.mittel.stabduebel]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.nachweise_holz]]

## Gebraucht von

- [[opencivil.projekt.verbindung_holz]]
- [[opencivil.verbindungen.arten.aussenbleche]]
- [[opencivil.verbindungen.arten.schlitzblech]]
- [[opencivil.verbindungen.arten.schlitzblech_bild]]
- [[opencivil.web.verbindungsdaten]]

## Formeln aus diesem Modul

- [[Hebelarm am Schlitzblech]] · `Holzverbindung.form_schreiben`
- [[Verschiebungsmodul eines Anschlusses mit Stabdübeln]] · `Holzverbindung._steifigkeit_schreiben`
- [[Verschiebungsmodul eines Stabdübels, Stahl–Holz]] · `Holzverbindung._steifigkeit_schreiben`
