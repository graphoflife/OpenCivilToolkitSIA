---
erzeugt: bd7b50d769a1
art: modul
tags: [modul]
---
> [!abstract] opencivil/nachweis/sproedes_versagen_zug.py
> sproedes Versagen unter Zug.
> Paket [[opencivil.nachweis]] · [Quelltext](../../opencivil/nachweis/sproedes_versagen_zug.py)

## VERANTWORTUNG

Prueft, ob die Bewehrung die Kraft uebernehmen kann, die der Beton beim
Reissen unter Zug abgibt – mit ihrem Widerstand:

```
N_Rd = A_s * f_yd  >=  N_Riss
```

SIA 262:2025, 4.3.1.2 verlangt das fuer jede Rissbeanspruchung, die Risskraft
mit `f_ct,eff` nach 4.4.1.3. Gefuehrt wurde bis 2026-12-03 nur das
Rissmoment ([[opencivil.nachweis.sproedes_versagen]]); die Risskraft hielt
allein die Zwaengung auf Normalkraft
([[opencivil.nachweis.mindestbewehrung]]), gegen die zulaessige
Stahlspannung – bei normaler Anforderung `f_yk`, also 15 % weniger
Bewehrung als hier. Ein eigener Nachweis, nach Vorgabe aus (Benutzer,
2026-12-03): wer die Bewehrung gegen Zug nicht braucht, sieht ihn nicht.


## WIE DIE ZWAENGUNG

Die Risskraft ist dieselbe wie bei der Zwaengung auf Normalkraft
([[opencivil.nachweis.rissgroessen]]), und so wird sie geteilt: die
Platte je Lage der Tragrichtung mit der gezogenen Haelfte, der gezeichnete
Querschnitt am ganzen Querschnitt gegen alle Staebe
([[opencivil.nachweis.risskraftnachweis]]). Anders sind der Widerstand
– `f_yd` statt `sigma_s,adm` – und die Dicke: die Begrenzung massiger
Bauteile auf 500 mm gilt der Rissbreite (4.4.2.3.7), nicht dem Widerstand;
hier reisst immer der ganze Querschnitt.

`f_yd` und nicht die Werte, mit denen die Tragsicherheit rechnet: der
Nachweis haelt den Widerstand gegen die Rissbeanspruchung, und der
Widerstand ist ein Bemessungswert.


## EINHEITEN

Alles in SI-Basis.

## Inhalt

### Zugversagen

```python
class Zugversagen(Nachweis)
```

Was das sproede Versagen unter Zug an der Platte
([[opencivil.nachweis.sproedes_versagen_zug#SproedesVersagenZug|SproedesVersagenZug]]) und am gezeichneten Querschnitt
([[opencivil.nachweis.sproedes_versagen_zug#SproedesVersagenZugQA|SproedesVersagenZugQA]]) teilt: Name, Thema, Kuerzel, Normstelle
und den ersten Satz der Herleitung – wie
[[opencivil.nachweis.mindestbewehrung#Normalzwang|Normalzwang]] bei der
Zwaengung.

- `THEMA = T('Sprödes Versagen unter Zug')`
- `REFERENZ = 'SIA 262:2025, 4.3.1.2'`
- `ART = 'SZ'`
- `KUERZEL = 'SZ'` – Im Zeichen des Erfuellungsgrads, und wie er heisst.
- `BENENNUNG = T('sprödes Versagen unter Zug')`
- `EINLEITUNG = T('Unter Zug reisst ein zu schwach bewehrter Querschnitt und versagt …` – Der erste Satz der Herleitung.

### Zuglage

```python
@dataclass
class Zuglage(Fallausgang)
```

Was der Nachweis fuer eine Lage gefunden hat: A_s·f_yd gegen N_Riss.

- `lage: Bewehrungslage`
- `a_s: float = 0.0`
- `f_yd: float = 0.0`

#### Zuglage.N_Rd

```python
@property
def N_Rd(self) -> float
```

### SproedesVersagenZug

```python
class SproedesVersagenZug(Zugversagen, Lagennachweis)
```

Sproedes Versagen unter Zug an der Platte: je Lage der Tragrichtung ihr
Widerstand gegen die Risskraft ihrer Haelfte
([[opencivil.nachweis.lagennachweis#Lagennachweis|Lagennachweis]]). Wie die Zwaengung auf
Normalkraft jede Lage, auch die leere: der Querschnitt reisst ueber die
ganze Dicke, und eine Haelfte ohne Stahl versagt.

- `NUR_MIT_STAHL = False`

#### SproedesVersagenZug.ansatz

```python
def ansatz(self, e: Eingaben, p: Protokoll) -> Wert
```

Die Risskraft der gezogenen Querschnittshaelfte, ueber die ganze Dicke.

#### SproedesVersagenZug.eine_lage

```python
def eine_lage(self, e: Eingaben, lage: Bewehrungslage, N_Riss: Wert) -> Zuglage
```

#### SproedesVersagenZug._n_rd

```python
def _n_rd(self, erg: Zuglage) -> Wert
```

Der Widerstand der Lage – in Tabelle und Herleitung.

#### SproedesVersagenZug.protokoll_lage

```python
def protokoll_lage(self, p: Protokoll, e: Eingaben, erg: Zuglage, N_Riss: Wert) -> None
```

### SproedesVersagenZugQA

```python
class SproedesVersagenZugQA(Zugversagen, Risskraftnachweis)
```

Der ganze Querschnitt reisst unter Zug: seine Risskraft gegen Σ A_s·f_yd
aller Staebe ([[opencivil.nachweis.risskraftnachweis#Risskraftnachweis|Risskraftnachweis]]).

- `AM_QUERSCHNITT = T('Am gezeichneten Querschnitt reisst der ganze Beton, und alle Stäbe…`
- `SPANNGLIEDER = T('nicht mitgezählt, weder ihre Vorspannung in N_Riss noch ihr Widers…`
- `WIDERSTAND = ('N_Rd', 'N_{Rd}', 'N_Rd')`
- `TITEL_WIDERSTAND = T('Zugwiderstand der Bewehrung')`
- `REFERENZ_WIDERSTAND = Zugversagen.REFERENZ`

#### SproedesVersagenZugQA.glieder

```python
def glieder(self, e: Eingaben, p: Protokoll, werte: Zwischenwerte, staebe: Sequence[Stabangabe]) -> List[Tuple[Wert, Wert]]
```

Je Stahl seine Flaeche und sein `f_yd`, in der Folge seines ersten Stabs.


## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.latex]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.nachweis.lagennachweis]]
- [[opencivil.nachweis.rissgroessen]]
- [[opencivil.nachweis.risskraftnachweis]]
- [[opencivil.nachweis.spannungsgrenzen]]
- [[opencivil.nachweis.stabgrenzen]]
- [[opencivil.querschnitt.analyse]]
- [[opencivil.querschnitt.lagenaufbau]]
- [[opencivil.querschnitt.platte]]

## Gebraucht von

- [[opencivil.projekt.aufbau.platte]]
- [[opencivil.projekt.aufbau.querschnittsanalyse]]

## Formeln aus diesem Modul

- [[Zugwiderstand der Lage]] · `SproedesVersagenZug.protokoll_lage`
