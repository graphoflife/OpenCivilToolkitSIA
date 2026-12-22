---
erzeugt: f237892bc1e3
art: modul
tags: [modul]
---
> [!abstract] opencivil/einwirkungen/windbeiwerte.py
> die Druck- und Kraftbeiwerte des Winds, SIA 261:2020, Anhang C.
> Paket [[opencivil.einwirkungen]] · [Quelltext](../../opencivil/einwirkungen/windbeiwerte.py)

## VERANTWORTUNG

Die Tabellen 31 bis 41 der geschlossenen Gebäude mit Flach-, Sattel- oder
Pultdach ([[opencivil.einwirkungen.windbeiwerte#Konstanten|TABELLEN]]): je Tabelle die Form, an der gemessen ist
(h : b : d und die Neigungen), und je Windrichtung φ die Beiwerte. Und
welche einer Form am nächsten kommt ([[opencivil.einwirkungen.windbeiwerte#naechste|naechste]]).


## WIE GELESEN

Jede Zahl am Seitenbild (S. 82 bis 87). Die Gegenprobe steht in
`tests/test_wind.py`: die Drücke der grossen Flächen, über das Gebäude der
Tabelle summiert, geben deren Kraftbeiwerte. Sie deckt eine Unstimmigkeit
auf: Tabelle 40 druckt bei φ = 90° für die Fläche A +0.55, ihr eigenes c_f1
= −0.18 verlangt −0.55 – so steht es hier. Und Tabelle 40 und 41 drucken
bei φ = 0° für den Randstreifen o +1.0, wo alle anderen Sog zeigen: hier
gilt beides, ±1.0.


## FLÄCHEN

A ist die Wand links im Schnitt, B die rechts, C der Giebel hinten, D der
vorn; E und F die linke Hälfte des Dachs, hinten und vorn, G und H die
rechte. m und n sind Randstreifen des Dachs, o der einer Wand – örtlich
höher beansprucht, nicht zu den grossen Flächen dazuzuzählen. φ = 0° trifft
A, φ = 90° trifft C.


## NICHT DABEI

Sheddächer, offene Hallen, Vordächer, Hochhäuser und die übrigen Tabellen.

## Inhalt

### Beiwerte

```python
@dataclass(frozen=True)
class Beiwerte
```

Eine Zeile einer Tabelle: alles für eine Windrichtung.

- `phi: float` – Woher der Wind kommt, in Grad: 0 von links auf A, 90 von hinten auf C.
- `c_pe: Dict[str, Paar]` – Aussendruck je Fläche A bis H und je Randstreifen.
- `c_pi: Dict[str, Paar]` – Innendruck, je nachdem, wo die Undichtheit vorherrscht ([[opencivil.einwirkungen.windbeiwerte#Konstanten|UNDICHT]]).
- `c_f: Tuple[float, float, float]` – Quer zum First nach rechts, längs nach vorn und lotrecht nach unten.

#### Beiwerte.gespiegelt

```python
def gespiegelt(self) -> 'Beiwerte'
```

Dasselbe Gebäude von der anderen Seite gesehen: links und rechts vertauscht.

### Tabelle

```python
@dataclass(frozen=True)
class Tabelle
```

Eine Tabelle des Anhangs C.

- `nummer: int`
- `h: Paar` – Die Höhe zu d = 1 – zwei Grenzen, wo die Tabelle für einen Bereich gilt.
- `b: float` – Die Breite längs des Firsts zu d = 1.
- `neigung: Tuple[float, float]` – Wie steil das Dach links steigt und rechts fällt, in Grad; links negativ, wo es fällt.
- `zeilen: Tuple[Beiwerte, ...]`

#### Tabelle.gleichseitig

```python
@property
def gleichseitig(self) -> bool
```

#### Tabelle.abstand

```python
def abstand(self, h: float, b: float, neigung: Tuple[float, float]) -> float
```

Wie weit eine Form, je zu d = 1, von dieser weg ist – null heisst gleich.

#### Tabelle.fuer

```python
def fuer(self, neigung: Tuple[float, float]) -> 'Tabelle'
```

Die Tabelle, wie sie zum Gebäude steht. Eine mit ungleichen Seiten
gespiegelt, wo die steilere rechts liegt; einer mit gleichen fehlt
der Wind von rechts, er ist der gespiegelte von links.

### _paar

```python
def _paar(text: str) -> Paar
```

«-0.35», «±0.1» oder «0.15/-0.21».

### _lesen

```python
def _lesen(nummer: int, h: Paar, b: float, neigung: Tuple[float, float], text: str) -> Tabelle
```

Je Zeile φ, dann A bis H, m n o, c_pi gleichmässig und auf A bis D, c_f1 bis c_f3.

### naechste

```python
def naechste(h: float, b: float, d: float, neigung: Tuple[float, float]) -> Tabelle
```

Welche Tabelle einem Gebäude am nächsten kommt – zwischen ihnen wird nicht gerechnet.


## Konstanten

- `Paar = Tuple[float, float]` – Ein Beiwert oder ein Druck: sein grösster und sein kleinster Wert – gleich, wo es nur einen gibt.
- `WAENDE = ('A', 'B', 'C', 'D')`
- `DACH = ('E', 'F', 'G', 'H')`
- `STREIFEN = ('m', 'n', 'o')`
- `UNDICHT = ('glm', *WAENDE)` – Wo die Undichtheit vorherrscht: nirgends – gleichmässig verteilt –, oder in einer Wand.
- `NEIGUNGSMASS = 20.0` – So weit weicht eine Neigung ab, dass es zählt wie ein Verhältnis im Faktor e, in Grad. Nach Vorgabe, nicht aus der Norm: sie sagt nicht, welche Tabelle die nächste ist.
- `_GEGENUEBER = {'A': 'B', 'B': 'A', 'E': 'G', 'G': 'E', 'F': 'H', 'H': 'F'}` – Links und rechts vertauscht, wie bei [[opencivil.einwirkungen.windbeiwerte#Beiwerte.gespiegelt|Beiwerte.gespiegelt]].
- `TABELLEN = {t.nummer: t for t in (_lesen(31, (0.05, 0.3), 1.0, (0.0, 0.0), '\n 0…` – Die Tabellen 31 bis 41, je Zeile wie im Anhang C gedruckt.

## Gebraucht von

- [[opencivil.einwirkungen.wind]]
- [[opencivil.einwirkungen.windherleitung]]
- [[opencivil.web.schneewinddaten]]
