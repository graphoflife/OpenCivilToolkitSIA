---
erzeugt: bf06bef70a7f
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/nachweise_stahlknoten.py
> die Nachweise einer Stütze an einem Knoten (SIA 263:2013).
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/nachweise_stahlknoten.py)

## VERANTWORTUNG

Je Frage ein Nachweis mit einem Erfüllungsgrad je Kombination, aus den
Bausteinen ([[opencivil.verbindungen.stuetzenknoten|.stuetzenknoten]]):

- die Stütze gleich über und unter jedem Anschluss unter N und M (5.1.6, 5.2.6);
- der Schub in ihrem Steg, auch in den Schubfeldern (5.1.4, 6.6.3);
- der Steg, wo von vorn und hinten etwas an ihm sitzt (6.2.4, 5.1.4).


## N UND M

In den Klassen 1 und 2 plastisch: biegt sich die Stütze nur um die starke Achse
und ist V klein, mit (45), sonst linear mit (44). In Klasse 3 linear mit den
elastischen Widerständen. Eine Querkraft über der Hälfte von V_Rd mindert das
Moment mit (43).


## NACH VORGABE, NICHT NACHGESCHLAGEN

In Klasse 3 mindert die Querkraft im selben Verhältnis wie plastisch. Um die
schwache Achse nimmt V_y den Flanschen den Anteil (V_y/V_y,Rd)². Zwei Kräfte am
selben Stück Steg zählen zusammen, auch wo sie verschieden gerichtet sind.


## EINHEITEN

SI-Basis.

## Inhalt

### ort

```python
def ort(s: Schnitt) -> str
```

Wo ein Schnitt liegt, etwa «z = 145 mm, gleich darunter».

### verlauf_schreiben

```python
def verlauf_schreiben(p: Protokoll, wirkung: Knotenwirkung) -> None
```

Was in der Stütze von oben nach unten wirkt.

### Stuetzennachweis

```python
class Stuetzennachweis(Verbindungsnachweis)
```

Ein Nachweis an der Stütze eines Knotens.

#### Stuetzennachweis.fall

```python
def fall(self, e, p, w, b, wirkung) -> Fallausgang
```

#### Stuetzennachweis.am_knoten

```python
def am_knoten(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, k: Knotenbausteine, s: Knotenwirkung) -> Fallausgang
```

### Knotenstuetze

```python
class Knotenstuetze(Stuetzennachweis)
```

Die Stütze gleich über und unter jedem Anschluss unter N und M.

- `THEMA = T('Stütze am Knoten')`
- `ART = 'M-N'`
- `FELD = 'knotenstuetze'`

#### Knotenstuetze.am_knoten

```python
def am_knoten(self, e, p, w, k, s) -> Fallausgang
```

#### Knotenstuetze._neben_querkraft

```python
@staticmethod
def _neben_querkraft(p: Protokoll, w: Zwischenwerte, e: Eingaben, st: Stuetze, a: Ausgenuetzt, achse: str, R: Wert, M_V: float) -> Wert
```

Was eine grosse Querkraft vom Biegewiderstand lässt.

#### Knotenstuetze._mit_normalkraft

```python
@staticmethod
def _mit_normalkraft(p: Protokoll, w: Zwischenwerte, st: Stuetze, a: Ausgenuetzt, paare: Sequence[Tuple[Wert, Wert]]) -> Vergleich
```

(45): was N vom Biegewiderstand um die starke Achse lässt.

### Stuetzenschub

```python
class Stuetzenschub(Stuetzennachweis)
```

Der Schub in der Stütze, an jeder Höhe des Knotens.

- `THEMA = T('Schub in der Stütze')`
- `ART = 'V'`
- `FELD = 'stuetzenschub'`

#### Stuetzenschub.am_knoten

```python
def am_knoten(self, e, p, w, k, s) -> Fallausgang
```

### Stegbeidseits

```python
class Stegbeidseits(Stuetzennachweis)
```

Der Steg, an dem vorn und hinten auf derselben Höhe etwas sitzt: er bekommt beides.

- `THEMA = T('Steg von beiden Seiten')`
- `ART = '2V'`
- `FELD = 'stegbeidseits'`

#### Stegbeidseits.am_knoten

```python
def am_knoten(self, e, p, w, k, s) -> Fallausgang
```

#### Stegbeidseits._gelocht

```python
@staticmethod
def _gelocht(e: Eingaben, p: Protokoll, w: Zwischenwerte, paar: Stegpaar, kraefte: Tuple[Schnittkraefte, Schnittkraefte], name: str, i: int) -> Vergleich
```

Dieselben Schrauben drücken von beiden Seiten auf dieselbe Lochwand.

#### Stegbeidseits._geschweisst

```python
@staticmethod
def _geschweisst(e: Eingaben, p: Protokoll, w: Zwischenwerte, paar: Stegpaar, kraefte: Tuple[Schnittkraefte, Schnittkraefte], name: str, i: int) -> Vergleich
```

Zwei Bleche, das eine vorn, das andere hinten: der Steg daneben bekommt beide Querkräfte.


## Konstanten

- `REFERENZ_NORMALKRAFT = 'SIA 263:2013, 5.1.2.1, (38)'`
- `REFERENZ_BIEGUNG = 'SIA 263:2013, 5.1.3'`
- `REFERENZ_ELASTISCH = 'SIA 263:2013, 5.2.3, (52)'`
- `REFERENZ_V_M = 'SIA 263:2013, 5.1.5.2, (43)'`
- `REFERENZ_N_M = 'SIA 263:2013, 5.1.6.2, (45)'`
- `REFERENZ_LINEAR = 'SIA 263:2013, 5.1.6.1, (44)'`
- `REFERENZ_LINEAR_ELASTISCH = 'SIA 263:2013, 5.2.6, (54)'`
- `NACHWEISE = (Knotenstuetze, Stuetzenschub, Stegbeidseits)` – In der Folge ihrer Herleitung.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.nachweis.qa_stahl_werte]]
- [[opencivil.verbindungen.gruppe]]
- [[opencivil.verbindungen.mittel.schraube]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.nachweise_knoten]]
- [[opencivil.verbindungen.stuetzenknoten]]

## Gebraucht von

- [[opencivil.projekt.aufbau.verbindung]]
- [[opencivil.verbindungen.arten.stahlknoten]]
- [[opencivil.verbindungen.nachweise_einleitung]]

## Formeln aus diesem Modul

- [[Beiwert für Biegung mit Normalkraft]] · `Knotenstuetze._mit_normalkraft`
- [[Bezogene Normalkraft einer Stütze am Knoten]] · `Knotenstuetze._mit_normalkraft`
- [[Biegewiderstand einer Stütze am Knoten]] · `Knotenstuetze._vergleich`
- [[Biegewiderstand einer Stütze neben einer Normalkraft]] · `Knotenstuetze._mit_normalkraft`
- [[Gleichgewicht an einem Stahlknoten]] · `verlauf_schreiben`
- [[Lochleibungskraft von beiden Seiten]] · `Stegbeidseits._gelocht`
- [[Normalkraft und Biegung einer Stütze am Knoten, linear]] · `Knotenstuetze._vergleich`
- [[Normalkraftwiderstand einer Stütze am Knoten]] · `Knotenstuetze._vergleich`
- [[Querkraft im Steg von beiden Seiten]] · `Stegbeidseits._gelocht`
