---
erzeugt: 9580f217288b
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/mittel/querdruck.py
> was Holz quer zur Faser und an seiner Stirn drücken darf.
> Paket [[opencivil.verbindungen.mittel]] · [Quelltext](../../opencivil/verbindungen/mittel/querdruck.py)

## VERANTWORTUNG

Eine Fläche, die quer zur Faser gedrückt wird ([[opencivil.verbindungen.mittel.querdruck#Druckflaeche|Druckflaeche]]), und was
sie trägt, nach einem der beiden Verfahren der SIA 265:2012:

- [[opencivil.verbindungen.mittel.querdruck#Verfahren|Verfahren]] `TABELLE`: (11) mit den Werten der Tabellen 6 und 7, die
  mit einem Vorholz oder an einem Endauflager höher sind;
- `ANHANG_C`: (137) bis (139) mit den Werten der Tabellen 45 und 46, einer
  Fläche, die in der Faser bis 30 mm weiter reicht, und dem Beiwert k_c,90.

Dazu die Stirn einer Stütze ([[opencivil.verbindungen.mittel.querdruck#Stirnflaeche|Stirnflaeche]]): gegen Holz trägt sie das
0.8-Fache ihrer Druckfestigkeit (6.9.1.1), gegen Stahl oder Beton die ganze
(6.9.1.3).


## NACH VORGABE, NICHT NACHGESCHLAGEN

Eine Schwelle, die an ihrem Ende gedrückt wird, bekommt den allgemeinen Wert:
die Zeile «Endauflagerung» gilt hier nur für das Auflager eines Trägers.


## EINHEITEN

SI-Basis; die Tafeln in N/mm².

## Inhalt

### Verfahren

```python
class Verfahren(Wahl)
```

Womit der Querdruck gerechnet wird – beide stehen in der Norm.

- `TABELLE = ('tabelle', beschriftung(T('Mit den Tabellen 6 und 7')), T('Die Konta…`
- `ANHANG_C = ('anhang_c', beschriftung(T('Mit dem Anhang C')), T('Eine Fläche, die…`

### Eindrueckung

```python
class Eindrueckung(Wahl)
```

Ob sich das Holz sichtbar eindrücken darf.

- `KLEIN = ('klein', beschriftung(T('Klein halten')), T('Mit den gewöhnlichen We…`
- `GROESSER = ('groesser', beschriftung(T('Darf grösser sein')), T('Mit den höheren…`

### Tafelwerte

```python
class Tafelwerte(NamedTuple)
```

f_c,90,d einer Sorte in N/mm²; wo es keinen höheren gibt, steht derselbe.

- `vorholz: float`
- `vorholz_groesser: float`
- `ende: float`
- `ende_groesser: float`
- `anhang: float` – Tabelle 45 oder 46.

### Druckflaeche

```python
@dataclass(frozen=True)
class Druckflaeche
```

Wo ein Holz quer zur Faser gedrückt wird.

- `rolle: str`
- `ort: str`
- `b: float` – Quer zur Faser.
- `l: float` – Längs der Faser.
- `vorholz: Tuple[float, ...]` – Wie weit das Holz links und rechts weitergeht, in der Faser – wo es weit genug ist, fehlt die Seite.
- `l_1: float` – Der lichte Abstand zur nächsten Kontaktfläche – nur für den Anhang C.
- `h: float`
- `auflager: bool` – Ob das Holz als Träger aufliegt oder belastet ist – sonst liegt es wie eine Schwelle auf.
- `traegerende: bool = False` – Ob hier ein Träger endet: dann gilt ohne Vorholz der Wert für Endauflager.

#### Druckflaeche.mit_vorholz

```python
@property
def mit_vorholz(self) -> bool
```

#### Druckflaeche.tafelwert

```python
def tafelwert(self, sorte: str, groesser: bool) -> Optional[float]
```

f_c,90,d für diese Lage in N/mm² – `None`: der allgemeine des Materials gilt.

#### Druckflaeche.l_ef

```python
@property
def l_ef(self) -> float
```

Die Länge, die mitträgt (139): beidseits kommt dazu, was Vorholz und Nachbar zulassen.

#### Druckflaeche.weit

```python
@property
def weit(self) -> bool
```

Ob die nächste Kontaktfläche weit genug weg ist, dass k_c,90 über eins sein darf.

#### Druckflaeche.k_c90

```python
def k_c90(self, art: Holzart, groesser: bool) -> float
```

### Stirnflaeche

```python
@dataclass(frozen=True)
class Stirnflaeche
```

Die Stirn einer Stütze, die gegen ein Holz stösst.

- `rolle: str`
- `ort: str`
- `b: float`
- `l: float`

### tabelle_von

```python
def tabelle_von(sorte: str, anhang: bool) -> str
```

Die Tabelle, aus der f_c,90,d einer Sorte kommt.


## Konstanten

- `TABELLE_6 = 'SIA 265:2012, Tabelle 6'`
- `TABELLE_7 = 'SIA 265:2012, Tabelle 7'`
- `TABELLE_45 = 'SIA 265:2012, Tabelle 45'`
- `TABELLE_46 = 'SIA 265:2012, Tabelle 46'`
- `REFERENZ_QUER = 'SIA 265:2012, 4.2.2.2, (11)'`
- `REFERENZ_ANHANG = 'SIA 265:2012, Anhang C, (137)'`
- `REFERENZ_FLAECHE = 'SIA 265:2012, Anhang C, (138)'`
- `REFERENZ_LAENGE = 'SIA 265:2012, Anhang C, (139)'`
- `REFERENZ_BEIWERT = 'SIA 265:2012, Anhang C'`
- `REFERENZ_STIRN = 'SIA 265:2012, 6.9.1.1'`
- `REFERENZ_STIRN_STEIF = 'SIA 265:2012, 6.9.1.3'`
- `VORHOLZ_AB = 0.1` – So viel Vorholz braucht es beidseits für den höheren Wert der Tabellen 6 und 7, m.
- `UEBERSTAND = 0.03` – So weit reicht die wirksame Fläche in der Faser höchstens über die Kontaktfläche hinaus, m.
- `STIRN = 0.8` – Was die Stirn eines Holzes trägt, das gegen Holz stösst, bezogen auf f_c,0,d.
- `TAFEL = {'C16': Tafelwerte(2.0, 2.6, 1.5, 2.6, 1.3), 'C24': Tafelwerte(2.3, 2…` – Neben dem allgemeinen Wert, den das Material selbst hat, je Sorte die übrigen.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.material.holz]]

## Gebraucht von

- [[opencivil.projekt.verbindung_holz]]
- [[opencivil.verbindungen.arten.druck]]
- [[opencivil.verbindungen.arten.holzauflager]]
- [[opencivil.verbindungen.arten.schwelle]]
- [[opencivil.verbindungen.druckstoss]]
- [[opencivil.verbindungen.nachweise_druck]]
- [[opencivil.verbindungen.nachweise_holzfuss]]
- [[opencivil.verbindungen.nachweise_vollgewinde]]
- [[opencivil.web.verbindungsdaten]]
