---
erzeugt: c9a97901165d
art: modul
tags: [modul]
---
> [!abstract] opencivil/geotechnik/verhalten.py
> wie ein Boden traegt.
> Paket [[opencivil.geotechnik]] · [Quelltext](../../opencivil/geotechnik/verhalten.py)

## VERANTWORTUNG

Die eine Wahl, die Pfahl, Grundbruch und Boeschung teilen ([[opencivil.geotechnik.verhalten#Verhalten|Verhalten]]):
drainiert mit wirksamen Spannungen, Reibungswinkel phi'_k und Kohaesion
c'_k; undrainiert mit totalen Spannungen und der undrainierten
Scherfestigkeit s_u,k. Alle zeigen sie als denselben Schalter (Benutzer,
2026-11-19); bis dahin hiess im Grundbruch phi = 0 undrainiert.

Dazu, welche Felder ein Boden je Verhalten liest ([[opencivil.geotechnik.verhalten#Verhalten.festigkeiten|Verhalten.festigkeiten]]),
und was ihm fehlt, damit er traegt ([[opencivil.geotechnik.verhalten#fehlende_festigkeit|fehlende_festigkeit]]) – bis
2026-12-11 stand beides je App da, im Pfahl, im Grundbruch, in der Boeschung
und in der Zeichnung des Pfahls.


## ZEICHEN

Wie SIA 267:2013, 1.2.1: phi'_k und c'_k, die charakteristischen Werte des
effektiven Reibungswinkels und der effektiven Kohaesion. Die undrainierte
Scherfestigkeit heisst dort c_u; hier s_u,k, wie im Buch, nach dem
Grundbruch und Pfahl rechnen. Bis 2026-12-11 schrieb der Grundbruch phi_k
und c_k ohne Strich.

## Inhalt

### Verhalten

```python
class Verhalten(Wahl)
```

Womit ein Boden traegt: drainiert mit Reibung und Kohaesion, undrainiert mit s_u.

- `DRAINIERT = 'drainiert'`
- `UNDRAINIERT = 'undrainiert'`

#### Verhalten.beschriftung

```python
@property
def beschriftung(self) -> str
```

#### Verhalten.erklaerung

```python
@property
def erklaerung(self) -> str
```

#### Verhalten.festigkeiten

```python
@property
def festigkeiten(self) -> Tuple[str, ...]
```

Die Felder, mit denen ein Boden so traegt – in der Folge von Maske und Herleitung.

### MitFestigkeit

```python
class MitFestigkeit(Protocol)
```

Was [[opencivil.geotechnik.verhalten#fehlende_festigkeit|fehlende_festigkeit]] liest: ein Eintrag oder der Boden einer Boeschung.

- `verhalten: Verhalten`
- `phi_k: float`
- `c_k: float`
- `s_u: float`

### fehlende_festigkeit

```python
def fehlende_festigkeit(boden: MitFestigkeit, *, kohaesion_genuegt: bool=False) -> Optional[str]
```

Was einem Boden fehlt, damit er traegt, als Satz ohne Punkt – None,
wenn ihm nichts fehlt. Drainiert braucht er Reibung; eine Boeschung
haelt auch mit Kohaesion allein (`kohaesion_genuegt`), Grundbruch und
Pfahl rechnen ohne Reibung undrainiert. Undrainiert braucht er s_u,k.


## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]

## Gebraucht von

- [[opencivil.boeschung.halt]]
- [[opencivil.boeschung.modell]]
- [[opencivil.boeschung.pruefen]]
- [[opencivil.boeschung.unendlich]]
- [[opencivil.boeschung.verfahren]]
- [[opencivil.erddruck.wand]]
- [[opencivil.geotechnik.fundament]]
- [[opencivil.geotechnik.gleiten]]
- [[opencivil.geotechnik.grundbruch]]
- [[opencivil.pfahl.boden]]
- [[opencivil.pfahl.pfahl]]
- [[opencivil.projekt.beispiele_boeschung]]
- [[opencivil.projekt.boden]]
- [[opencivil.projekt.grundbruch]]
- [[opencivil.projekt.pfahl]]
- [[opencivil.web.boeschungsdaten]]
- [[opencivil.web.katalogdaten]]
