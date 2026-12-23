---
erzeugt: 37501acd380b
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/stirnplatte.py
> ein Träger mit einer kurzen Stirnplatte.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/stirnplatte.py)

## VERANTWORTUNG

Eine Platte, quer am Ende des Trägers nur an seinen Steg geschweisst und mit
zwei Spalten Schrauben an eine Stütze oder einen Hauptträger geschraubt. Der
Anschluss trägt Querkraft, kein Moment: die Platte lässt die Flansche frei.


## WIE V HINÜBERGEHT

Aus dem Steg über zwei Kehlnähte in die Platte, dort nach beiden Seiten zu
den Schrauben, und gleichmässig auf alle Schrauben, weil V in der Ebene der
Fuge liegt. Jede Hälfte der Platte trägt V/2 wie ein kurzer Kragarm vom Steg
bis zu ihrer Spalte.


## NORMALKRAFT

Druck geht durch Kontakt in das tragende Bauteil. Zug biegt die Platte, und
die Schrauben bekommen Hebelkräfte; an einem Steg biegt auch Druck ihn quer.
Das bleibt offen, weil die SIA 263 dafür keine Formel gibt.


## DIE FORM

x ab der Fläche des tragenden Bauteils zum Träger hin, z ab der Achse des
Trägers nach oben, y quer zum Steg.


## EINHEITEN

SI-Basis; die Masse der Profile kommen in mm.

## Inhalt

### Auflage

```python
class Auflage(Wahl)
```

Woran die Stirnplatte geschraubt ist.

- `STUETZENFLANSCH = ('stuetzenflansch', beschriftung(T('Flansch der Stütze')), T('Die Pla…`
- `STUETZENSTEG = ('stuetzensteg', beschriftung(T('Steg der Stütze')), T('Die Platte li…`
- `TRAEGERSTEG = ('traegersteg', beschriftung(T('Steg eines Hauptträgers')), T('Die Pl…`

#### Auflage.am_steg

```python
@property
def am_steg(self) -> bool
```

### Form

```python
@dataclass(frozen=True)
class Form
```

Die Masse des Anschlusses in m – die Profile in mm, wie die Tabelle sie gibt.

- `anschluss: Auflage`
- `ende: Traegerende`
- `tragend: Profil`
- `schraube: Schraube`
- `bild: Schraubenbild` – Zwei Spalten, um `w` auseinander.
- `e_1: float`
- `e_2: float`
- `t: float`
- `a: float`
- `a_o: Optional[float]` – Von der Oberkante des Trägers zur Platte – `None`: in der Mitte.

#### Form.aus

```python
@classmethod
def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> 'Form'
```

Die Form aus den Wahlen ([[opencivil.verbindungen.arten.stirnplatte#Stirnplatte|Stirnplatte.WAHLEN]]) und je Feld seiner Zahl in m.

#### Form.w

```python
@property
def w(self) -> float
```

#### Form.traeger

```python
@property
def traeger(self) -> Profil
```

#### Form.h

```python
@property
def h(self) -> float
```

#### Form.t_w

```python
@property
def t_w(self) -> float
```

#### Form.h_p

```python
@property
def h_p(self) -> float
```

Die Höhe der Platte.

#### Form.b_p

```python
@property
def b_p(self) -> float
```

Die Breite der Platte.

#### Form.oben

```python
@property
def oben(self) -> float
```

Von der Oberkante des Trägers zur Oberkante der Platte.

#### Form.versatz

```python
@property
def versatz(self) -> float
```

Wie weit die Mitte der Platte über der Achse des Trägers liegt.

#### Form.b_a

```python
@property
def b_a(self) -> float
```

Vom Steg zu einer Spalte: so weit kragt eine Hälfte der Platte aus.

#### Form.t_an

```python
@property
def t_an(self) -> float
```

Die Dicke, an die geschraubt wird: Flansch oder Steg des tragenden Bauteils.

#### Form.w_mindestens

```python
def w_mindestens(self) -> float
```

Wie weit die Spalten auseinander stehen müssen, damit die Mutter
neben Steg und Naht des Trägers liegt – am Flansch einer Stütze auch
neben deren Steg und Ausrundung.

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

#### Form._am_tragenden

```python
def _am_tragenden(self) -> List[str]
```

Ob die Platte und der Träger an ihrem Platz am tragenden Bauteil Raum haben.

#### Form.nicht_geprueft

```python
def nicht_geprueft(self) -> Sequence[str]
```

Was diese Verbindung nicht prüft, je ein Satz.

#### Form.zeichnung

```python
def zeichnung(self) -> List[Sicht]
```

Ansicht und Blick auf die Platte.

#### Form.name_der_auflage

```python
@property
def name_der_auflage(self) -> str
```

Das Blech, an dem die Platte liegt, wie es in den Nachweisen heisst.

#### Form.bausteine

```python
def bausteine(self) -> Bausteine
```

#### Form.wirkung

```python
def wirkung(self, k: Verbindungskombination) -> Wirkung
```

V in den Schrauben, an der Naht und in Platte und Steg, N nur im Steg und an der Naht.

### Stirnplatte

```python
class Stirnplatte(Verbindung)
```

Ein Träger mit kurzer Stirnplatte – `stoffe` je Rolle: `traeger`, `blech`, `tragend`.

- `WAS = T('Kurze Stirnplatte')`
- `VORGABEN = (*VORGABEN_SCHRAUBEN, *VORGABEN_PLATTE, *traegerende.VORGABEN)`
- `FORM = Form`
- `WAHLEN = ('anschluss', 'traeger', 'tragend', 'groesse', 'klasse', 'fuge', 'abs…`
- `NACHWEISE = (pruefungen.Abscheren, pruefungen.Lochleibung, pruefungen.Lochriss, p…`
- `MASSE = ('t', 'a', 'w', 'p_1', 'e_1', 'e_2')`
- `KRAEFTE = (Kraftspalte(Mathe('V_{Ed}\\ [\\mathrm{kN}]'), lambda w: w.naht.V), K…`
- `anschluss: Auflage`
- `traeger: Profil`
- `tragend: Profil`
- `groesse: Schraubengroesse`
- `klasse: Festigkeitsklasse`
- `fuge: Scherfuge`
- `abstaende: Abstandswahl`
- `lage: Blechlage`
- `ausklinkung: Ausklinkung`

#### Stirnplatte.fuellen

```python
def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None
```

#### Stirnplatte.nachweise

```python
def nachweise(self) -> List[pruefungen.Verbindungsnachweis]
```

Die Normalkraft nur, wo eine Kombination sie so hat, dass sie etwas
biegt, den Rest des Trägers nur, wo er ausgeklinkt ist.

#### Stirnplatte.form_schreiben

```python
def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

Höhe und Breite der Platte und wie weit sie neben dem Steg auskragt.

### hinweise

```python
def hinweise(f: Form, e: Eingaben) -> List[str]
```

Was auffällt, ohne ein Nachweis zu sein: ob der Anschluss weich ist, und die Naht.


## Konstanten

- `HALBE_MUTTER = 0.9` – Das halbe Eckmass einer Mutter, als Teil des Schraubendurchmessers.
- `WEICH_BIS = 0.5` – Bis zu welcher Dicke, bezogen auf den Schraubendurchmesser, sich die Platte gut verbiegt.
- `VORGABEN_SCHRAUBEN = (Gruppe(T('Schraubenbild'), _reihen), Gruppe(T('Abstände der Schraube…` – Die Zahlen der Schrauben, je Gruppe eine Kachel der Maske und ein Kasten der Herleitung.
- `VORGABEN_PLATTE = (Gruppe(T('Platte und Naht'), _platte, nach=('lage',)),)` – Die Zahlen der Platte.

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
- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.arten.stirnplatte_bild]]
- [[opencivil.verbindungen.arten.traegerende]]
- [[opencivil.verbindungen.bausteine]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.gruppe]]
- [[opencivil.verbindungen.mittel.kehlnaht]]
- [[opencivil.verbindungen.mittel.schraube]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.projekt.verbindung]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.stirnplatte_bild]]
- [[opencivil.web.verbindungsdaten]]

## Formeln aus diesem Modul

- [[Breite einer Stirnplatte]] · `Stirnplatte.form_schreiben`
- [[Hebelarm in der Stirnplatte]] · `Stirnplatte.form_schreiben`
- [[Höhe einer Stirnplatte]] · `Stirnplatte.form_schreiben`
