---
erzeugt: 4fd91d7c99a0
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/mittel/schraube.py
> Schrauben im Stahlbau: Tabellen und Widerstände.
> Paket [[opencivil.verbindungen.mittel]] · [Quelltext](../../opencivil/verbindungen/mittel/schraube.py)

## VERANTWORTUNG

Grösse, Festigkeitsklasse und Lage der Scherfuge einer Schraube, mit den
Zahlen der Tabellen, und was sie nach SIA 263:2013, Tabelle 16 trägt:
Abscheren (73) bis (75) mit der Abminderung langer Anschlüsse (6.2.2.2)
und Lochleibung (76). Jeder Widerstand schreibt seine Herleitung.


## DIE ZAHLEN

f_yb und f_ub aus SIA 263:2013, Tabelle 2; Loch, Regel- und Mindestabstände
aus Tabelle 17. Den Spannungsquerschnitt A_s beschreibt die Norm nur mit
Flanken- und Kerndurchmesser; die Zahlen sind die des Regelgewindes nach
ISO 898-1. Zur Wahl stehen die Klassen 4.6, 8.8 und 10.9 und M12 bis M30
(Benutzer, 2026-12-22).


## LOCHLEIBUNG BEI SCHRÄGER KRAFT

(76) kennt eine Kraftrichtung. Eine schräge Kraft wird in die zwei
Richtungen des Schraubenbilds zerlegt, je mit ihrem eigenen Rand- und
Lochabstand, und beide zusammen quadratisch verglichen (nach Vorgabe, nicht
nachgeschlagen).


## EINHEITEN

SI-Basis; die Tabellen in mm, mm² und N/mm².

## Inhalt

### Abstaende

```python
class Abstaende(NamedTuple)
```

Loch- und Randabstände in mm: p in und quer zur Kraft, e_1 in ihrer Richtung, e_2 quer dazu.

- `p: float`
- `e_1: float`
- `e_2: float`

### Schraubengroesse

```python
class Schraubengroesse(Wahl)
```

Das Gewinde einer Schraube, mit den Zahlen der Tabellen.

- `M12 = 'M12'`
- `M16 = 'M16'`
- `M20 = 'M20'`
- `M24 = 'M24'`
- `M27 = 'M27'`
- `M30 = 'M30'`

#### Schraubengroesse.d

```python
@property
def d(self) -> float
```

Der Schaftdurchmesser in mm.

#### Schraubengroesse.d_0

```python
@property
def d_0(self) -> float
```

Der Lochdurchmesser in mm (Tabelle 17).

#### Schraubengroesse.A_s

```python
@property
def A_s(self) -> float
```

Der Spannungsquerschnitt in mm² – siehe Dateikopf.

#### Schraubengroesse.regel

```python
@property
def regel(self) -> Abstaende
```

Die Regelabstände (Tabelle 17).

#### Schraubengroesse.mindest

```python
@property
def mindest(self) -> Abstaende
```

Die Mindestabstände (Tabelle 17).

### Festigkeitsklasse

```python
class Festigkeitsklasse(Wahl)
```

Die Festigkeitsklasse einer Schraube (Tabelle 2).

- `K4_6 = '4.6'`
- `K8_8 = '8.8'`
- `K10_9 = '10.9'`

#### Festigkeitsklasse.f_yb

```python
@property
def f_yb(self) -> float
```

Die Streckgrenze in N/mm².

#### Festigkeitsklasse.f_ub

```python
@property
def f_ub(self) -> float
```

Die Zugfestigkeit in N/mm².

### Scherfuge

```python
class Scherfuge(Wahl)
```

Was von der Schraube in der Scherfuge liegt.

- `GEWINDE = ('gewinde', beschriftung(T('Gewinde')), T('Das Gewinde reicht bis in …`
- `SCHAFT = ('schaft', beschriftung(T('Schaft')), T('In der Fuge liegt der glatte…`

### Schraube

```python
@dataclass(frozen=True)
class Schraube
```

Eine Schraube, wie sie gewählt ist.

- `groesse: Schraubengroesse`
- `klasse: Festigkeitsklasse`
- `fuge: Scherfuge = Scherfuge.GEWINDE`

#### Schraube.name

```python
@property
def name(self) -> str
```

#### Schraube.d

```python
@property
def d(self) -> float
```

#### Schraube.d_0

```python
@property
def d_0(self) -> float
```

#### Schraube.flaeche

```python
@property
def flaeche(self) -> float
```

Der Querschnitt in der Scherfuge, m².

#### Schraube.faktor

```python
@property
def faktor(self) -> float
```

Der Anteil von f_ub auf Abscheren: 0.6, mit dem Gewinde einer 10.9 in der Fuge 0.5.

#### Schraube.referenz

```python
@property
def referenz(self) -> str
```

Die Gleichung der Tabelle 16, die gilt.

### klemmhinweis

```python
def klemmhinweis(s: Schraube, dicke: float) -> List[str]
```

Ob eine Schraube mehr klemmt, als eine nicht vorgespannte soll – dann ein Satz.

### beta_lang

```python
def beta_lang(L_j: float, d: float) -> float
```

Die Abminderung eines Anschlusses der Länge `L_j` (6.2.2.2) – 1.0, solange er nicht lang ist.

### abscheren_schreiben

```python
def abscheren_schreiben(p: Protokoll, w: Zwischenwerte, s: Schraube, gamma_M2: Wert, L_j: float) -> Wert
```

Der Scherwiderstand je Fuge, mit der Abminderung eines langen Anschlusses.

### zug

```python
def zug(s: Schraube, gamma_M2: float) -> float
```

Der Zugwiderstand einer Schraube (77), N – immer im Gewinde.

### zug_schreiben

```python
def zug_schreiben(p: Protokoll, w: Zwischenwerte, s: Schraube, gamma_M2: Wert) -> Wert
```

[[opencivil.verbindungen.mittel.schraube#zug|zug]] mit seiner Herleitung.

### massgebender_rand

```python
def massgebender_rand(e: Optional[float], p: Optional[float], d_0: float) -> Optional[float]
```

Der Abstand, der in (76) eingeht: der Rand e_1, oder p_1 - d_0/2, wo die
Löcher näher beieinander liegen. `None`: kein Rand und kein zweites
Loch in dieser Richtung, es gilt die obere Grenze.

### lochleibung

```python
def lochleibung(*, e: Optional[float], p: Optional[float], d: float, d_0: float, t: float, f_u: float, gamma_M2: float) -> float
```

Der Widerstand auf Lochleibung in einer Richtung (76), N.

### lochleibung_schreiben

```python
def lochleibung_schreiben(p: Protokoll, w: Zwischenwerte, *, index: str, s: Schraube, t: Wert, f_u: Wert, gamma_M2: Wert, e: Optional[float], abstand: Optional[float], titel: str) -> Wert
```

[[opencivil.verbindungen.mittel.schraube#lochleibung|lochleibung]] in einer Richtung, mit ihrer Herleitung – `index`
steht an ihren Zeichen, `titel` nennt Bauteil und Richtung.


## Konstanten

- `TABELLE_2 = 'SIA 263:2013, 3.4.2, Tabelle 2'`
- `TABELLE_17 = 'SIA 263:2013, 6.2.6.2, Tabelle 17'`
- `REFERENZ_LANG = 'SIA 263:2013, 6.2.2.2, Figur 25'`
- `REFERENZ_LOCHLEIBUNG = 'SIA 263:2013, Tabelle 16, (76)'`
- `REFERENZ_ZUG = 'SIA 263:2013, Tabelle 16, (77)'`
- `REFERENZ_ZUG_UND_SCHUB = 'SIA 263:2013, 6.2.2.6, (78)'`
- `LANG_AB = 15.0` – Ab dem Wievielfachen des Durchmessers ein Anschluss als lang gilt (6.2.2.2).
- `REFERENZ_KLEMMDICKE = 'SIA 263:2013, 6.2.6.3'`
- `KLEMMDICKE_BIS = 5.0` – So viele Durchmesser dick darf sein, was eine nicht vorgespannte Schraube klemmt.
- `_TAFEL = {Schraubengroesse.M12: (14.0, 84.3, Abstaende(40, 25, 20), Abstaende(…` – Je Grösse Loch, A_s, Regel- und Mindestabstände.

## Braucht

- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.wahl]]
- [[opencivil.core.wert]]

## Gebraucht von

- [[opencivil.projekt.verbindung]]
- [[opencivil.projekt.verbindung_frei]]
- [[opencivil.projekt.verbindung_fuss]]
- [[opencivil.projekt.verbindung_holz]]
- [[opencivil.projekt.verbindung_stahl]]
- [[opencivil.verbindungen.arten.auflage]]
- [[opencivil.verbindungen.arten.einspannung]]
- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.arten.freierknoten]]
- [[opencivil.verbindungen.arten.knotenblech]]
- [[opencivil.verbindungen.arten.mit_bolzen]]
- [[opencivil.verbindungen.arten.profilstoss]]
- [[opencivil.verbindungen.arten.stirnplatte]]
- [[opencivil.verbindungen.arten.stuetzenstoss]]
- [[opencivil.verbindungen.arten.winkelanschluss]]
- [[opencivil.verbindungen.bausteine]]
- [[opencivil.verbindungen.frei.fugen]]
- [[opencivil.verbindungen.mittel.anker]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.nachweise_frei]]
- [[opencivil.verbindungen.nachweise_stahlknoten]]
- [[opencivil.verbindungen.stuetzenknoten]]
- [[opencivil.web.verbindungsdaten]]

## Formeln aus diesem Modul

- [[Abminderung eines langen Schraubenanschlusses]] · `abscheren_schreiben`
- [[Lochleibungswiderstand]] · `lochleibung_schreiben`
- [[Lochleibungswiderstand bei kleinem Lochabstand]] · `lochleibung_schreiben`
- [[Lochleibungswiderstand, obere Grenze]] · `lochleibung_schreiben`
- [[Querschnitt des Schafts]] · `abscheren_schreiben`
- [[Scherwiderstand einer Schraube]] · `abscheren_schreiben`
- [[Scherwiderstand, abgemindert]] · `abscheren_schreiben`
- [[Zugwiderstand einer Schraube]] · `zug_schreiben`
