---
erzeugt: aaafe82cc840
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/knotenblech.py
> ein Stab an einem Knotenblech.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/knotenblech.py)

## VERANTWORTUNG

Ein Stab eines Verbands oder Fachwerks – ein Winkel, zwei Winkel oder
Flachstähle beidseits des Blechs –, mit einer Reihe Schrauben an einem
Blech, das an einen Gurt oder eine Stütze geschweisst ist. Der Anschluss
trägt eine Normalkraft, keine Querkraft und kein Moment.


## DIE FORM

x längs des Stabs, null, wo seine Systemlinie die Naht trifft, zum Stab hin;
z quer dazu nach oben, null auf der Systemlinie. Der Rücken des Winkels liegt
unten. In x folgen der Abstand g bis zum Ende des Stabs, e_1 zur ersten
Schraube, p_1 von Schraube zu Schraube und e_K bis zum Ende des Blechs. Die
Naht läuft unter dem Winkel α durch den Nullpunkt; ihre Mitte liegt e_N
daneben.


## WO DIE KRAFT LIEGT (nach Vorgabe, nicht nachgeschlagen)

Die Schrauben eines Winkels sitzen neben seiner Schwerachse. Liegt die
Systemlinie auf der Schwerachse, tragen die Schrauben dazu das Moment N · e;
das ist die Vorgabe, auf der sicheren Seite. Liegt sie auf den Schrauben,
tragen sie nur N, und der Stab trägt N · e als Biegung – die gehört zu
seinem eigenen Nachweis (SIA 263:2013, 5.4.1.2).


## DAS KNOTENBLECH (nach Vorgabe, nicht nachgeschlagen)

Die Kraft breitet sich ab der vordersten Schraube unter 30° aus. An der
hintersten trägt der Streifen, der so entsteht, soweit das Blech dort reicht.
Die SIA 263 verlangt ein Tragmodell im Gleichgewicht (5.4.1.8), nennt aber
keine Breite.


## EINHEITEN

SI-Basis; die Masse der Winkel kommen in mm.

## Inhalt

### Stabform

```python
class Stabform(Wahl)
```

Was angeschlossen wird.

- `WINKEL = ('winkel', beschriftung(T('Winkel', zusammenhang='stahlprofil')), T('…`
- `FLACHSTAHL = ('flachstahl', beschriftung(T('Flachstahl')), T('Nur für Zug: unter D…`

### Stabzahl

```python
class Stabzahl(Wahl)
```

Wie viele gleiche Profile der Stab hat.

- `EINER = ('einer', '1', T('Auf einer Seite des Blechs: jede Schraube schert ei…`
- `ZWEI = ('zwei', '2', T('Beidseits des Blechs: jede Schraube schert zweimal a…`

#### Stabzahl.anzahl

```python
@property
def anzahl(self) -> int
```

### Schenkelwahl

```python
class Schenkelwahl(Wahl)
```

Welcher Schenkel eines ungleichschenkligen Winkels am Blech liegt.

- `LANG = ('lang', beschriftung(T('Der längere')), T('Der längere Schenkel lieg…`
- `KURZ = ('kurz', beschriftung(T('Der kürzere')), T('Der kürzere Schenkel lieg…`

### Systemlinie

```python
class Systemlinie(Wahl)
```

Worauf die Kraft des Stabs liegt – siehe Dateikopf.

- `SCHWERACHSE = ('schwerachse', beschriftung(T('Auf der Schwerachse')), T('Die Schrau…`
- `SCHRAUBEN = ('schrauben', beschriftung(T('Auf den Schrauben')), T('Die Schrauben …`

### Form

```python
@dataclass(frozen=True)
class Form
```

Die Masse des Anschlusses in m – siehe Dateikopf.

- `winkel: Optional[Winkelprofil]` – `None`: ein Flachstahl.
- `lang: bool`
- `stabzahl: int`
- `auf_schwerachse: bool`
- `schraube: Schraube`
- `anzahl: int`
- `p_1: float`
- `e_1: float`
- `e_K: float`
- `b_s: float` – Die Breite, mit der ein Stab am Blech liegt.
- `t_s: float`
- `w: float`
- `t: float`
- `b_K: float`
- `alpha: float`
- `g: float`
- `l_K: float`
- `e_N: float`
- `a: float`

#### Form.aus

```python
@classmethod
def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> 'Form'
```

Die Form aus den Wahlen ([[opencivil.verbindungen.arten.knotenblech#Knotenblech|Knotenblech.WAHLEN]]) und je Feld seiner Zahl in SI.

#### Form.name_des_stabs

```python
@property
def name_des_stabs(self) -> str
```

«2 L 80 x 80 x 8», «FL 80 x 10».

#### Form.bild

```python
@property
def bild(self) -> Schraubenbild
```

#### Form.A

```python
@property
def A(self) -> float
```

Die Fläche eines der Stäbe.

#### Form.e_s

```python
@property
def e_s(self) -> float
```

Vom Rücken zum Schwerpunkt des Stabs.

#### Form.z_r

```python
@property
def z_r(self) -> float
```

Wie weit die Schrauben über der Systemlinie liegen.

#### Form.stab_z

```python
@property
def stab_z(self) -> Tuple[float, float]
```

Der Rücken und der andere Rand des Stabs.

#### Form.schrauben_x

```python
@property
def schrauben_x(self) -> List[float]
```

#### Form.ende

```python
@property
def ende(self) -> float
```

Wo das Blech endet.

#### Form.auf_der_naht

```python
def auf_der_naht(self, s: float) -> Punkt
```

Der Punkt der Naht, `s` vom Nullpunkt.

#### Form.umriss

```python
@property
def umriss(self) -> List[Punkt]
```

Das Knotenblech: unten an der Naht, unten und oben am Ende, oben an der Naht.

#### Form.raender_hinten

```python
@property
def raender_hinten(self) -> Tuple[float, float]
```

Von der hintersten Schraube, der an der Naht, quer zum Stab zu den Rändern des Blechs.

#### Form.rand_K

```python
@property
def rand_K(self) -> float
```

Der kleinste Abstand einer Schraube von einem Längsrand des Blechs.

#### Form.b_eff

```python
@property
def b_eff(self) -> float
```

Wie breit der Streifen an der hintersten Schraube ist – siehe Dateikopf.

#### Form.zu_klein

```python
def zu_klein(self) -> Dict[str, float]
```

Je Abstand unter seinem Mindestwert (Tabelle 17) diesen Mindestwert, m.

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

#### Form.raumbild

```python
def raumbild(self) -> Raumbild
```

#### Form.bausteine

```python
def bausteine(self) -> Bausteine
```

#### Form.wirkung

```python
def wirkung(self, k: Verbindungskombination) -> Wirkung
```

Was N in den Schrauben, im Streifen und an der Naht bewirkt.

### _abstand

```python
def _abstand(p: Punkt, kante: Tuple[Punkt, Punkt]) -> float
```

Der Abstand eines Punkts von der Geraden durch eine Kante.

### Knotenblech

```python
class Knotenblech(Verbindung)
```

Ein Stab an einem Knotenblech – `stoffe` je Rolle: `stab`, `blech`, `tragend`.

- `WAS = T('Stab an Knotenblech')`
- `VORGABEN = (*VORGABEN_SCHRAUBEN, *VORGABEN_BLECH)`
- `FORM = Form`
- `AM_KNOTEN = True`
- `WAHLEN = ('stabform', 'winkel', 'schenkel', 'stabzahl', 'linie', 'groesse', 'k…`
- `NACHWEISE = (pruefungen.Abscheren, pruefungen.Lochleibung, pruefungen.Lochriss, p…`
- `MASSE = ('anzahl', 't', 'a', 'l_K', 'alpha', 'p_1', 'e_1')`
- `KRAEFTE = (Kraftspalte(Mathe('N_{Ed}\\ [\\mathrm{kN}]'), lambda w: w.schrauben[…`
- `NIMMT = ('N',)`
- `stabform: Stabform`
- `winkel: Optional[Winkelprofil]`
- `schenkel: Schenkelwahl`
- `stabzahl: Stabzahl`
- `linie: Systemlinie`
- `groesse: Schraubengroesse`
- `klasse: Festigkeitsklasse`
- `fuge: Scherfuge`
- `abstaende: Abstandswahl`

#### Knotenblech.fuellen

```python
def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None
```

#### Knotenblech.am_knoten

```python
def am_knoten(self, b: Verbindungsbefund) -> Optional[Knotenanschluss]
```

N wirkt längs des Stabs durch den Punkt, wo seine Systemlinie die Naht trifft.

#### Knotenblech.form_schreiben

```python
def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

Wo die Kraft liegt, wie breit das Blech trägt, und was an der Naht ankommt.


## Konstanten

- `AUSBREITUNG = math.radians(30.0)` – Unter diesem Winkel breitet sich die Kraft im Knotenblech aus – siehe Dateikopf.
- `VORGABEN_SCHRAUBEN = (Gruppe(T('Schraubenreihe'), _anzahl), Gruppe(T('Abstände der Schraub…` – Die Zahlen der Schrauben.
- `VORGABEN_BLECH = (Gruppe(T('Stab'), _stab, nach=('stabform',)), Gruppe(T('Knotenblech …` – Die Zahlen des Stabs und des Blechs.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wahl]]
- [[opencivil.stahlprofile.winkel]]
- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.arten.knotenblech_bild]]
- [[opencivil.verbindungen.bausteine]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.gruppe]]
- [[opencivil.verbindungen.mittel.kehlnaht]]
- [[opencivil.verbindungen.mittel.schraube]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.stuetzenknoten]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.projekt.verbindung]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.knotenblech_bild]]
- [[opencivil.web.verbindungsdaten]]

## Formeln aus diesem Modul

- [[Mittragende Breite eines Knotenblechs]] · `Knotenblech.form_schreiben`
- [[Schrauben neben der Schwerachse eines Winkels]] · `Knotenblech.form_schreiben`
