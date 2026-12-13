---
erzeugt: 9b1404dde7c2
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/mappe.py
> mehrere Projekte in einer Datei.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/mappe.py)

## VERANTWORTUNG

Die [[opencivil.projekt.mappe#Mappe|Mappe]] haelt die Projekte, die zusammen gespeichert und geoeffnet
werden – «Wohnhaus», «Halle». Gerechnet wird je Projekt, jedes fuer sich;
die Mappe prueft nur, was zwischen ihnen gilt: es gibt mindestens eines, und
jedes heisst anders. Am Namen erkennt man ein Projekt in der Oberflaeche, in
Meldungen und im Zwischenspeicher des Dienstes ([[opencivil.web.speicher]]).


## MIT IHRER DATENFASSUNG

Seit 2026-12-04 schreibt die Mappe die Nummer ihrer Form mit:
`{"datenfassung": 1, "projekte": [...]}` ([[opencivil.projekt.datenfassung|.datenfassung]]).
[[opencivil.projekt.mappe#Mappe.aus_dict|Mappe.aus_dict]] liest nur die Form von heute, das Gegenstueck zu
[[opencivil.projekt.mappe#Mappe.als_dict|Mappe.als_dict]]; eine Datei, wie sie auch frueher gespeichert sein
mag, oeffnet [[opencivil.projekt.mappe#Mappe.oeffnen|Mappe.oeffnen]] – und sagt, was dabei angepasst ist.
Eine Datei mit einem einzelnen Projekt, wie bis 2026-11-20 gespeichert,
wird so eine Mappe mit diesem einen.

## Inhalt

### projekt_aus_datei

```python
def projekt_aus_datei(roh: Any) -> Projekt
```

Ein Projekt, wie es in einer Datei steht: erkannt ([[opencivil.projekt.mappe#Konstanten|KENNFELDER]]),
gelesen und geprueft – durch denselben Leser wie alles andere
([[opencivil.projekt.lesen]]), nicht durch eine zweite Pruefung in
JavaScript. Er liest nur die Form von heute: eine aeltere bringt vorher
[[opencivil.projekt.mappe#Mappe.oeffnen|Mappe.oeffnen]] hoch, und eine fremde Datei nennt das erste Feld,
das er nicht kennt.

### Mappe

```python
@dataclass
class Mappe
```

Die Projekte einer Datei, in der Reihenfolge, in der die Oberflaeche sie zeigt.

- `projekte: List[Projekt] = field(default_factory=list)`

#### Mappe.pruefen

```python
def pruefen(self) -> None
```

Prueft jedes Projekt ([[opencivil.projekt.projekt#Projekt.pruefen|Projekt.pruefen]]) und was zwischen ihnen gilt.

#### Mappe._zwischen_pruefen

```python
def _zwischen_pruefen(self) -> None
```

Mindestens ein Projekt, und jedes mit eigenem Namen: an ihm waehlt man
es aus. Ein leerer Name hiesse in der Oberflaeche ein leerer Knopf.

#### Mappe.als_dict

```python
def als_dict(self) -> Dict[str, Any]
```

#### Mappe.form

```python
@staticmethod
def form() -> Dict[str, Dict[str, Any]]
```

Die Form einer gespeicherten Mappe von heute, Pfad fuer Pfad
([[opencivil.projekt.feldkatalog#dateiform|dateiform]]) – je Datenfassung
eingefroren ([[opencivil.projekt.datenfassung|datenfassung]]).

#### Mappe.oeffnen

```python
@classmethod
def oeffnen(cls, roh: Any) -> Tuple['Mappe', List[str]]
```

Eine Mappe aus einer Datei, aus welcher Datenfassung auch immer:
hochgebracht ([[opencivil.projekt.datenfassung#hochbringen|hochbringen]]),
gelesen und geprueft – dazu die Saetze, was dabei angepasst ist,
keine, wo die Datei schon in der Form von heute dasteht.

#### Mappe.aus_dict

```python
@classmethod
def aus_dict(cls, roh: Any) -> 'Mappe'
```

Eine Mappe in der Form von heute, gelesen und geprueft – das
Gegenstueck zu [[opencivil.projekt.mappe#Mappe.als_dict|als_dict]]. Eine Datei einer aelteren
Datenfassung oeffnet [[opencivil.projekt.mappe#Mappe.oeffnen|oeffnen]].


## Konstanten

- `KENNFELDER = ('name', 'materialien', *(art.liste for art in BAUTEILE))` – Woran ein Projekt in einer Datei zu erkennen ist – mindestens eines davon muss dastehen. Jedes Feld eines Projekts hat eine Vorgabe, `{}` liest sich darum als leeres Projekt: wer beim Oeffnen eine falsche Datei erwischte, bekaeme wortlos ein leeres und haette seine Arbeit verloren.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.datenfassung]]
- [[opencivil.projekt.feldkatalog]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.projekt]]

## Gebraucht von

- [[opencivil.projekt]]
- [[opencivil.projekt.projekt]]
