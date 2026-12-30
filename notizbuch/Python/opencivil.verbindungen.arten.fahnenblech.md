---
erzeugt: 26a59826179a
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/fahnenblech.py
> ein Träger an einem Fahnenblech.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/fahnenblech.py)

## VERANTWORTUNG

Ein Blech, stehend an eine Stütze oder einen Hauptträger geschweisst; der
Steg des Trägers ist daran geschraubt, einschnittig. Der Anschluss trägt
Querkraft und eine Normalkraft, kein Moment.


## DAS GELENK (Benutzer, 2026-12-22)

Die Norm verlangt, den Abstand z zwischen Naht und Schrauben zu erfassen
(SIA 263:2013, 6.6.3.1), sagt aber nicht, wo das Gelenk liegt. An der Naht:
die Schrauben tragen V · z. In den Schrauben: Blech und Naht tragen es.
«Beides» rechnet je mit dem ungünstigen Fall und ist die Vorgabe.


## DIE FORM

x ab der Fläche, an der das Blech angeschweisst ist, zum Träger hin; z ab der
Achse des Trägers nach oben. In x folgen der Spalt g, der Abstand e_T zur
ersten Lochreihe, p_2 zur zweiten und e_2 bis zum Ende des Blechs.


## DER RISS IM STEG DES TRÄGERS

Hat der Träger seine Flansche, reisst der Steg unter V nicht nach unten aus.
Der Block geht von der untersten Schraube bis zum oberen Flansch oder, ist
der Träger ausgeklinkt, bis zu dieser Kante ([[opencivil.verbindungen.arten.traegerende|.traegerende]]; SIA
263:2013, Figuren 29 und 30).


## EINHEITEN

SI-Basis; die Masse der Profile kommen in mm.

## Inhalt

### Anschluss

```python
class Anschluss(Wahl)
```

Woran das Fahnenblech geschweisst ist.

- `STUETZENFLANSCH = ('stuetzenflansch', beschriftung(T('Flansch der Stütze')), T('Das Ble…`
- `STUETZENSTEG = ('stuetzensteg', beschriftung(T('Steg der Stütze')), T('Das Blech ste…`
- `TRAEGERSTEG = ('traegersteg', beschriftung(T('Steg eines Hauptträgers')), T('Das Bl…`

#### Anschluss.am_steg

```python
@property
def am_steg(self) -> bool
```

### Gelenk

```python
class Gelenk(Wahl)
```

Wo das Gelenk liegt – siehe Dateikopf.

- `BEIDES = ('beides', beschriftung(T('Beides')), T('Schrauben und Naht je mit ih…`
- `NAHT = ('naht', beschriftung(T('An der Naht')), T('Die Schrauben tragen V · …`
- `SCHRAUBEN = ('schrauben', beschriftung(T('In den Schrauben')), T('Blech und Naht …`

### Blechlage

```python
class Blechlage(Wahl)
```

Wie hoch das Blech am Träger sitzt.

- `MITTE = ('mitte', beschriftung(T('In der Mitte')), T('Auf halber Höhe des Trä…`
- `EIGENE = ('eigene', beschriftung(T('Eigene Lage')), T('Mit dem Abstand von der…`

### Abstandswahl

```python
class Abstandswahl(Wahl)
```

Woher die Abstände der Schrauben kommen.

- `REGEL = ('regel', beschriftung(T('Regelabstände')), T('Nach Tabelle 17 der SI…`
- `EIGENE = ('eigene', beschriftung(T('Eigene Abstände')), T('Frei, ab den Mindes…`

### Spalten

```python
class Spalten(Wahl)
```

Wie viele Schrauben nebeneinander stehen.

- `EINE = ('eine', '1', T('Eine Lochreihe: das Übliche, der Träger kann sich gu…`
- `ZWEI = ('zwei', '2', T('Zwei Lochreihen nebeneinander: mehr Schrauben, aber …`

#### Spalten.anzahl

```python
@property
def anzahl(self) -> int
```

### Form

```python
@dataclass(frozen=True)
class Form
```

Die Masse des Anschlusses in m – die Profile in mm, wie die Tabelle sie gibt.

- `anschluss: Anschluss`
- `ende: Traegerende`
- `tragend: Profil`
- `schraube: Schraube`
- `bild: Schraubenbild`
- `e_1: float`
- `e_2: float`
- `e_T: float`
- `t: float`
- `g: float`
- `a: float`
- `a_o: Optional[float]` – Von der Oberkante des Trägers zum Blech – `None`: in der Mitte.

#### Form.aus

```python
@classmethod
def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> 'Form'
```

Die Form aus den Wahlen ([[opencivil.verbindungen.arten.fahnenblech#Fahnenblech|Fahnenblech.WAHLEN]]) und je Feld seiner Zahl in
m, wie es gilt – aus dem Rechenwerk oder dem Eintrag.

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

Die Höhe des Blechs.

#### Form.b_p

```python
@property
def b_p(self) -> float
```

Wie weit das Blech vorsteht.

#### Form.z

```python
@property
def z(self) -> float
```

Der Hebelarm: von der Naht zum Schwerpunkt der Schrauben.

#### Form.oben

```python
@property
def oben(self) -> float
```

Von der Oberkante des Trägers zur Oberkante des Blechs.

#### Form.versatz

```python
@property
def versatz(self) -> float
```

Wie weit die Mitte des Blechs über der Achse des Trägers liegt.

#### Form.t_an

```python
@property
def t_an(self) -> float
```

Die Dicke, an die geschweisst wird: Flansch oder Steg des tragenden Bauteils.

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
def wirkung(self, k: Verbindungskombination, gelenk: Gelenk) -> Wirkung
```

Was V und N in den Schrauben und an der Naht bewirken, je mit dem Moment des Gelenks.

### Fahnenblech

```python
class Fahnenblech(Verbindung)
```

Ein Träger an einem Fahnenblech – `stoffe` je Rolle: `traeger`, `blech`, `tragend`.

- `WAS = T('Fahnenblech')`
- `HILFE = HILFE`
- `VORGABEN = (*VORGABEN_SCHRAUBEN, *VORGABEN_BLECH, *traegerende.VORGABEN)`
- `FORM = Form`
- `AM_KNOTEN = True`
- `WAHLEN = ('anschluss', 'traeger', 'tragend', 'groesse', 'klasse', 'fuge', 'spa…`
- `NACHWEISE = pruefungen.NACHWEISE`
- `MASSE = ('t', 'a', 'g', 'e_T', 'p_1', 'e_1')`
- `KRAEFTE = (Kraftspalte(Mathe('V_{Ed}\\ [\\mathrm{kN}]'), lambda w: w.naht.V), K…`
- `anschluss: Anschluss`
- `traeger: Profil`
- `tragend: Profil`
- `groesse: Schraubengroesse`
- `klasse: Festigkeitsklasse`
- `fuge: Scherfuge`
- `spalten: Spalten`
- `abstaende: Abstandswahl`
- `lage: Blechlage`
- `ausklinkung: Ausklinkung`
- `gelenk: Gelenk`

#### Fahnenblech.fuellen

```python
def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None
```

#### Fahnenblech.am_knoten

```python
def am_knoten(self, b: Verbindungsbefund) -> Optional[Knotenanschluss]
```

V greift dort an, wo das Gelenk am weitesten weg liegen kann.

#### Fahnenblech.nachweise

```python
def nachweise(self) -> List[pruefungen.Verbindungsnachweis]
```

Den Steg des tragenden Bauteils und den Rest des Trägers nur, wo es sie gibt.

#### Fahnenblech.form_schreiben

```python
def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

Höhe, Hebelarm und wo das Gelenk liegt.

#### Fahnenblech.legende

```python
def legende(self, b: Verbindungsbefund) -> List[str]
```

### hinweise

```python
def hinweise(f: Form, e: Eingaben) -> List[str]
```

Was auffällt, ohne ein Nachweis zu sein: ob sich der Träger verdrehen
kann, und ob die Naht zu den Blechen passt.


## Konstanten

- `REFERENZ_HEBEL = 'SIA 263:2013, 6.6.3.1'`
- `VORGABEN_SCHRAUBEN = (Gruppe(T('Schraubenbild'), _reihen), Gruppe(T('Abstände der Schraube…` – Die Zahlen der Schrauben, je Gruppe eine Kachel der Maske und ein Kasten der Herleitung.
- `VORGABEN_BLECH = (Gruppe(T('Blech und Naht'), _blech, nach=('lage',)),)` – Die Zahlen des Blechs.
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
- [[opencivil.verbindungen.arten.fahnenblech_bild]]
- [[opencivil.verbindungen.arten.traegerende]]
- [[opencivil.verbindungen.bausteine]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.gruppe]]
- [[opencivil.verbindungen.hilfe]]
- [[opencivil.verbindungen.legende]]
- [[opencivil.verbindungen.mittel.kehlnaht]]
- [[opencivil.verbindungen.mittel.schraube]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.stuetzenknoten]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.projekt.verbindung]]
- [[opencivil.projekt.verbindung_stahl]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.blechform]]
- [[opencivil.verbindungen.arten.fahnenblech_bild]]
- [[opencivil.verbindungen.arten.knotenblech]]
- [[opencivil.verbindungen.arten.profilstoss]]
- [[opencivil.verbindungen.arten.rohr]]
- [[opencivil.verbindungen.arten.stirnplatte]]
- [[opencivil.verbindungen.arten.stuetzenstoss]]
- [[opencivil.verbindungen.arten.winkelanschluss]]
- [[opencivil.web.verbindungsdaten]]

## Formeln aus diesem Modul

- [[Hebelarm am Fahnenblech]] · `Fahnenblech.form_schreiben`
- [[Höhe eines Fahnenblechs]] · `Fahnenblech.form_schreiben`
