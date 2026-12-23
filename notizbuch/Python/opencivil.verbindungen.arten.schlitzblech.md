---
erzeugt: 2ebcbb6eeb03
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/schlitzblech.py
> ein Holz an Schlitzblechen mit Stabdübeln.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/schlitzblech.py)

## VERANTWORTUNG

Das Ende eines Holzes mit einem bis vier Blechen in Schlitzen und
Stabdübeln, die durch alles gehen: die Form, ihre Vorgaben, und was die
Nachweise von ihr bekommen. Der Anschluss trägt N, V und ein Moment.


## DIE KRÄFTE

V, N und M gelten am Gelenk, dem Punkt auf der Achse des Holzes, an dem es
gerechnet ist – im Abstand u vor dem Hirnholz. Bis zu den Stabdübeln wächst
das Moment um V · z; liegen sie neben der Achse, bringt auch N eines. So
verlangt es die Norm: äussere Ausmitten stecken nicht in ihren Werten
(SIA 265:2012, 6.1.1.10).


## DIE FORM

x ab dem Gelenk in das Holz hinein, z ab seiner Achse nach oben. In x folgen
u bis zum Hirnholz, a_3 bis zur ersten Spalte, a_1 je Spalte und e_x bis zum
Ende der Bleche. Die Schlitze gehen über die ganze Höhe.


## DIE TEILUNG

Zwei Seitenhölzer t_1 und zwischen den Blechen Mittelhölzer t_2. Als Regel
ist t_2 = 2 · t_1: so bekommt jedes Blech gleich viel Holz, und die Norm gibt
für beide Fugen eine Formel.


## EINHEITEN

SI-Basis.

## Inhalt

### Blechzahl

```python
class Blechzahl(Wahl)
```

Wie viele Bleche im Holz stecken.

- `EINS = ('1', '1', T('Ein Blech in der Mitte: das Übliche bis etwa 160 mm Hol…`
- `ZWEI = ('2', '2', T('Zwei Bleche: vier Scherfugen je Stabdübel'))`
- `DREI = ('3', '3', T('Drei Bleche: sechs Scherfugen je Stabdübel'))`
- `VIER = ('4', '4', T('Vier Bleche: acht Scherfugen je Stabdübel'))`

#### Blechzahl.anzahl

```python
@property
def anzahl(self) -> int
```

### Teilung

```python
class Teilung(Wahl)
```

Wo die Schlitze in der Breite liegen.

- `REGEL = ('regel', beschriftung(T('Gleichmässig')), T('Das Holz zwischen den B…`
- `EIGENE = ('eigene', beschriftung(T('Eigene Teilung')), T('Mit der Dicke t_1 de…`

### Abstandswahl

```python
class Abstandswahl(Wahl)
```

Woher die Abstände der Stabdübel kommen.

- `REGEL = ('regel', beschriftung(T('Regelabstände')), T('Nach Tabelle 20 der SI…`
- `EIGENE = ('eigene', beschriftung(T('Eigene Abstände')), T('Frei, ab den Mindes…`

### Duebellage

```python
class Duebellage(Wahl)
```

Wie hoch die Stabdübel im Holz sitzen.

- `MITTE = ('mitte', beschriftung(T('In der Mitte')), T('Auf halber Höhe des Hol…`
- `EIGENE = ('eigene', beschriftung(T('Eigene Lage')), T('Mit dem Abstand von der…`

### Verstaerkung

```python
class Verstaerkung(Wahl)
```

Was das Holz gegen Aufreissen quer zur Faser hält.

- `KEINE = ('keine', beschriftung(T('Keine')), T('Nur das Holz selbst'))`
- `EIGENE = ('eigene', beschriftung(T('Mit Verstärkung')), T('Etwa Vollgewindesch…`

### Form

```python
@dataclass(frozen=True)
class Form
```

Die Masse des Anschlusses in m.

- `stift: Stabduebel`
- `bild: Schraubenbild`
- `lagen: Holzlagen`
- `b: float`
- `h: float`
- `u: float`
- `a_3: float`
- `t: float`
- `s: float`
- `e_x: float`
- `e_z: float`
- `a_o: Optional[float]` – Von der Oberkante des Holzes zur obersten Reihe – `None`: in der Mitte.
- `quer: bool` – Ob eine Kombination die Ränder oben und unten beansprucht.
- `zug: bool` – Ob eine das Hirnholz beansprucht.
- `verstaerkt: bool`

#### Form.aus

```python
@classmethod
def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> 'Form'
```

Die Form aus den Wahlen ([[opencivil.verbindungen.arten.schlitzblech#Schlitzblech|Schlitzblech.WAHLEN]]) und je Feld
seiner Zahl in SI – aus dem Rechenwerk oder dem Eintrag.

#### Form.z

```python
@property
def z(self) -> float
```

Der Hebelarm: vom Gelenk zum Schwerpunkt der Stabdübel.

#### Form.z_stellen

```python
@property
def z_stellen(self) -> int
```

Wie viele Stellen der Hebelarm in mm braucht: mit gerader Zahl Spalten oft einen halben.

#### Form.versatz

```python
@property
def versatz(self) -> float
```

Wie weit die Mitte der Stabdübel über der Achse des Holzes liegt.

#### Form.rand_oben

```python
@property
def rand_oben(self) -> float
```

#### Form.rand_unten

```python
@property
def rand_unten(self) -> float
```

#### Form.h_p

```python
@property
def h_p(self) -> float
```

Die Höhe der Bleche.

#### Form.blech_x

```python
@property
def blech_x(self) -> List[float]
```

Die Mitte jedes Blechs in der Breite des Holzes, ab seiner Mitte.

#### Form.zu_klein

```python
def zu_klein(self) -> Dict[str, float]
```

Je Abstand unter seinem Mindestwert diesen Mindestwert, m. Ein Rand,
den keine Kombination beansprucht, darf kleiner sein (Tabelle 20).

#### Form.pruefen

```python
def pruefen(self) -> List[str]
```

Was nicht zusammenpasst, je ein Satz.

#### Form.nicht_geprueft

```python
def nicht_geprueft(self) -> Sequence[str]
```

Was diese Verbindung nicht prüft, je ein Satz.

#### Form.zeichnung

```python
def zeichnung(self) -> List[Sicht]
```

Ansicht und Schnitt.

#### Form.bausteine

```python
def bausteine(self, holzart: Holzart) -> Bausteine
```

#### Form.kraefte

```python
def kraefte(self, k: Verbindungskombination) -> Schnittkraefte
```

V, N und M im Schwerpunkt aller Stabdübel.

#### Form.wirkung

```python
def wirkung(self, k: Verbindungskombination, je_blech: float) -> Wirkung
```

Dasselbe, und was davon das Blech mit dem Anteil `je_blech` bekommt:
in seinen Löchern und am Gelenk.

### Schlitzblech

```python
class Schlitzblech(Verbindung)
```

Ein Holz an Schlitzblechen – `stoffe` je Rolle: `holz` und `blech`.

- `WAS = T('Schlitzblech')`
- `VORGABEN = (*VORGABEN_STABDUEBEL, *VORGABEN_ANSCHLUSS)`
- `FORM = Form`
- `WAHLEN = ('groesse', 'abstaende', 'bleche', 'teilung', 'lage', 'verstaerkung',…`
- `NACHWEISE = (*am_holz.NACHWEISE, am_blech.Lochleibung, am_blech.Lochriss, am_blec…`
- `MASSE = ('b', 'h', 'reihen', 'spalten', 'a_1', 'a_2', 'a_3', 't')`
- `KRAEFTE = (Kraftspalte(Mathe('V_{Ed}\\ [\\mathrm{kN}]'), lambda w: w.holz.V), K…`
- `NIMMT = ('V', 'N', 'M')`
- `groesse: Stabduebelgroesse`
- `abstaende: Abstandswahl`
- `bleche: Blechzahl`
- `teilung: Teilung`
- `lage: Duebellage`
- `verstaerkung: Verstaerkung`
- `feuchteklasse: Feuchteklasse`
- `datenblatt: str`
- `quer: bool`
- `zug: bool`

#### Schlitzblech.beiwerte_anmelden

```python
def beiwerte_anmelden(self) -> None
```

#### Schlitzblech.holzart

```python
@property
def holzart(self) -> Holzart
```

#### Schlitzblech.fuellen

```python
def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None
```

#### Schlitzblech._hinweise

```python
def _hinweise(self, f: Form) -> List[str]
```

Was auffällt, ohne ein Nachweis zu sein.

#### Schlitzblech.form_schreiben

```python
def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

Die Holzdicken, der Hebelarm, wovon gerechnet wird – und wie steif der Anschluss ist.


## Konstanten

- `REFERENZ_AUSMITTE = 'SIA 265:2012, 6.1.1.10'`
- `REFERENZ_LOCH = 'SIA 265:2012, 8.5.4'`
- `REFERENZ_FACHWERK = 'SIA 265:2012, 5.3.6.2.2'`
- `BLECHRAND = 1.4` – So viele Lochdurchmesser bis zum Rand des Blechs, mindestens (nach Vorgabe, wie bei den Schrauben des Stahlbaus).
- `TOLERANZ = 1e-09` – Unter diesem Abstand gelten zwei Masse als gleich, m.
- `VORGABEN_STABDUEBEL = (Gruppe(T('Stabdübel'), _duebel), Gruppe(T('Abstände der Stabdübel'),…` – Die Zahlen der Stabdübel, je Gruppe eine Kachel der Maske und ein Kasten der Herleitung.
- `VORGABEN_ANSCHLUSS = (Gruppe(T('Holz'), _holz, nach=('lage', 'verstaerkung')), Gruppe(T('S…` – Die Zahlen des Holzes und der Bleche.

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
- [[opencivil.verbindungen.arten.schlitzblech_bild]]
- [[opencivil.verbindungen.bausteine]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.gruppe]]
- [[opencivil.verbindungen.mittel.stabduebel]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.nachweise_holz]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.projekt.verbindung]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.schlitzblech_bild]]
- [[opencivil.web.verbindungsdaten]]

## Formeln aus diesem Modul

- [[Hebelarm am Schlitzblech]] · `Schlitzblech.form_schreiben`
- [[Mittelholz zwischen Schlitzblechen]] · `Schlitzblech._teilung_schreiben`
- [[Seitenholz neben Schlitzblechen]] · `Schlitzblech._teilung_schreiben`
- [[Verschiebungsmodul eines Anschlusses mit Stabdübeln]] · `Schlitzblech._steifigkeit_schreiben`
- [[Verschiebungsmodul eines Stabdübels, Stahl–Holz]] · `Schlitzblech._steifigkeit_schreiben`
