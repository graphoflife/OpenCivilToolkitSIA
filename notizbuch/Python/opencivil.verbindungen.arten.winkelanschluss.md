---
erzeugt: 271ce83ed070
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/winkelanschluss.py
> der Winkelanschluss: ein Träger an ein oder zwei Winkeln.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/winkelanschluss.py)

## VERANTWORTUNG

Ein oder zwei Winkel, mit einem Schenkel an den Steg eines I-Trägers
geschraubt und mit dem anderen an den Flansch oder Steg einer Stütze oder an
den Steg eines Hauptträgers: ihre Vorgaben, ihre Form ([[opencivil.verbindungen.arten.winkelanschluss#Form|Form]]) und das
Bauteil im Rechenwerk ([[opencivil.verbindungen.arten.winkelanschluss#Winkelanschluss|Winkelanschluss]]). Geschweisst wird nichts.


## DAS GELENK

Der Träger kann sich verdrehen, weil sich die Schenkel am tragenden Bauteil
biegen: das Gelenk liegt an dessen Fläche. V wirkt also dort, im Rücken der
Winkel. Von dort sind es w_1 bis zu den Schrauben im Trägersteg: sie bekommen
V und das Moment V · w_1. Am tragenden Bauteil trägt jeder Winkel seinen Teil
von V, und seine Schrauben sitzen w_2 neben dem Rücken: sie bekommen dazu
V · w_2 in der Ebene des Schenkels. Ein einzelner Winkel trägt V aus der
Mitte des Trägerstegs, um dessen halbe Dicke weiter weg.


## AUF DER SICHEREN SEITE

Die Schrauben am tragenden Bauteil tragen dieses Moment allein. Zwei Winkel
stützen sich oben auch gegenseitig am Steg ab; das zählt nicht mit.


## WAS N BEDEUTET

N wirkt in der Achse des Trägers. Zug biegt die Schenkel am tragenden Bauteil
auf, und dafür gibt die SIA 263 keine Formel; Druck kann den Schenkel am Steg
ausknicken und an einem Steg auch diesen biegen. Beides steht da als «offen».


## ANNAHMEN, NICHT NACHGESCHLAGEN

Wo das Gelenk liegt, dass die Schrauben am tragenden Bauteil das Moment
allein tragen, und wie weit eine Mutter neben der Ausrundung sitzt.


## EINHEITEN UND ACHSEN

SI-Basis. x vom tragenden Bauteil in den Träger, 0 an dessen Fläche, dort wo
die Winkel anliegen; z nach oben, 0 auf der Achse des Trägers.

## Inhalt

### Winkelzahl

```python
class Winkelzahl(Wahl)
```

Wie viele Winkel den Träger halten.

- `EINER = ('einer', '1', T('Auf einer Seite des Stegs: jede Schraube im Steg sc…`
- `ZWEI = ('zwei', '2', T('Beidseits des Stegs: jede Schraube im Steg schert zw…`

#### Winkelzahl.anzahl

```python
@property
def anzahl(self) -> int
```

### Stegschenkel

```python
class Stegschenkel(Wahl)
```

Welcher Schenkel eines ungleichschenkligen Winkels am Träger liegt.

- `LANG = ('lang', beschriftung(T('Der längere')), T('Der längere Schenkel lieg…`
- `KURZ = ('kurz', beschriftung(T('Der kürzere')), T('Der kürzere Schenkel lieg…`

### Form

```python
@dataclass(frozen=True)
class Form
```

Die Masse des Anschlusses in m – die Profile in mm, wie die Tabellen sie geben.

- `anschluss: Auflage`
- `ende: Traegerende`
- `tragend: Profil`
- `winkel: Winkelprofil`
- `lang: bool` – Ob der längere Schenkel am Trägersteg liegt.
- `anzahl: int`
- `schraube: Schraube`
- `bild: Schraubenbild` – Die Spalte in einem Schenkel, in beiden dieselbe.
- `e_1: float`
- `w_1: float`
- `w_2: float`
- `g: float`
- `a_o: Optional[float]` – Von der Oberkante des Trägers zu den Winkeln – `None`: in der Mitte.

#### Form.aus

```python
@classmethod
def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> 'Form'
```

Die Form aus den Wahlen ([[opencivil.verbindungen.arten.winkelanschluss#Winkelanschluss|Winkelanschluss.WAHLEN]]) und je Feld seiner Zahl in m.

#### Form.traeger

```python
@property
def traeger(self) -> Profil
```

#### Form.t

```python
@property
def t(self) -> float
```

#### Form.b_1

```python
@property
def b_1(self) -> float
```

Der Schenkel am Trägersteg.

#### Form.b_2

```python
@property
def b_2(self) -> float
```

Der Schenkel am tragenden Bauteil.

#### Form.h_W

```python
@property
def h_W(self) -> float
```

Wie lang ein Winkel ist, lotrecht.

#### Form.e_T

```python
@property
def e_T(self) -> float
```

Vom Ende des Trägers zu seinen Schrauben.

#### Form.e_S

```python
@property
def e_S(self) -> float
```

Der Randabstand im Schenkel am Trägersteg.

#### Form.e_A

```python
@property
def e_A(self) -> float
```

Der Randabstand im Schenkel am tragenden Bauteil.

#### Form.w

```python
@property
def w(self) -> float
```

Von Spalte zu Spalte am tragenden Bauteil, über den Trägersteg.

#### Form.z_2

```python
@property
def z_2(self) -> float
```

Der Hebelarm von V zu den Schrauben am tragenden Bauteil – siehe Dateikopf.

#### Form.oben

```python
@property
def oben(self) -> float
```

Von der Oberkante des Trägers zur Oberkante der Winkel.

#### Form.versatz

```python
@property
def versatz(self) -> float
```

Wie weit die Mitte der Winkel über der Achse des Trägers liegt.

#### Form.zu_klein

```python
def zu_klein(self) -> Dict[str, float]
```

Je Abstand unter seinem kleinsten Wert diesen, m: die Randabstände der
Tabelle 17, und w_1 und w_2, damit die Mutter neben der Ausrundung liegt.

#### Form.pruefen

```python
def pruefen(self) -> List[str]
```

Was nicht zusammenpasst, je ein Satz.

#### Form._am_tragenden

```python
def _am_tragenden(self) -> List[str]
```

Ob die Winkel und der Träger an ihrem Platz am tragenden Bauteil Raum haben.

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

V und N in den Schrauben am Steg, je Winkel V in denen am tragenden Bauteil.

### Winkelanschluss

```python
class Winkelanschluss(Verbindung)
```

Ein Träger an Winkeln – `stoffe` je Rolle: `traeger`, `blech` (die Winkel), `tragend`.

- `WAS = T('Winkelanschluss')`
- `HILFE = HILFE`
- `VORGABEN = (*VORGABEN_SCHRAUBEN, *VORGABEN_WINKEL, *traegerende.VORGABEN)`
- `FORM = Form`
- `AM_KNOTEN = True`
- `WAHLEN = ('anschluss', 'traeger', 'tragend', 'winkel', 'schenkel', 'winkelzahl…`
- `NACHWEISE = (pruefungen.Abscheren, pruefungen.Lochleibung, pruefungen.Lochriss, p…`
- `MASSE = ('reihen', 'p_1', 'e_1', 'w_1', 'w_2', 'g')`
- `KRAEFTE = (Kraftspalte(Mathe('V_{Ed}\\ [\\mathrm{kN}]'), lambda w: w.naht.V), K…`
- `anschluss: Auflage`
- `traeger: Profil`
- `tragend: Profil`
- `winkel: Winkelprofil`
- `schenkel: Stegschenkel`
- `winkelzahl: Winkelzahl`
- `groesse: Schraubengroesse`
- `klasse: Festigkeitsklasse`
- `fuge: Scherfuge`
- `abstaende: Abstandswahl`
- `lage: Blechlage`
- `ausklinkung: Ausklinkung`

#### Winkelanschluss.fuellen

```python
def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None
```

#### Winkelanschluss.am_knoten

```python
def am_knoten(self, b: Verbindungsbefund) -> Optional[Knotenanschluss]
```

V greift an der Fläche der Stütze an: die Schrauben am Trägersteg tragen das Moment bis dorthin.

#### Winkelanschluss.nachweise

```python
def nachweise(self) -> List[pruefungen.Verbindungsnachweis]
```

Die Normalkraft nur, wo eine Kombination eine hat, den Rest des Trägers nur ausgeklinkt.

#### Winkelanschluss.form_schreiben

```python
def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

Wie lang die Winkel sind, ihre Randabstände und die Hebelarme der Schrauben.

#### Winkelanschluss.legende

```python
def legende(self, b: Verbindungsbefund) -> List[str]
```


## Konstanten

- `VORGABEN_SCHRAUBEN = (Gruppe(T('Schraubenreihe'), _reihen), Gruppe(T('Abstände der Schraub…` – Die Zahlen der Schrauben, je Gruppe eine Kachel der Maske und ein Kasten der Herleitung.
- `VORGABEN_WINKEL = (Gruppe(T('Winkel', zusammenhang='stahlprofil'), _winkel, nach=('lage…` – Die Zahlen der Winkel.
- `HILFE = {'bauteile': {'zeilen': [[T('Träger'), T('was angeschlossen wird, ein…` – Die Hilfe je Kapitel ihrer Maske.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wahl]]
- [[opencivil.stahlprofile.tabelle]]
- [[opencivil.stahlprofile.winkel]]
- [[opencivil.verbindungen.arten.auflage]]
- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.arten.traegerende]]
- [[opencivil.verbindungen.arten.winkelanschluss_bild]]
- [[opencivil.verbindungen.bausteine]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.gruppe]]
- [[opencivil.verbindungen.hilfe]]
- [[opencivil.verbindungen.legende]]
- [[opencivil.verbindungen.mittel.schraube]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.stuetzenknoten]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.projekt.verbindung]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.winkelanschluss_bild]]
- [[opencivil.web.verbindungsdaten]]

## Formeln aus diesem Modul

- [[Hebelarm an einem einzelnen Winkel]] · `Winkelanschluss.form_schreiben`
- [[Länge eines Anschlusswinkels]] · `Winkelanschluss.form_schreiben`
- [[Randabstand im Schenkel eines Winkels]] · `Winkelanschluss.form_schreiben`
- [[Randabstand im Steg vor einem Winkel]] · `Winkelanschluss.form_schreiben`
