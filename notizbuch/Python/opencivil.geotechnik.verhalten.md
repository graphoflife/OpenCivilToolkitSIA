---
erzeugt: 6dbecdd071f1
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

Dazu, welche Kennwerte eines Bodens je Verhalten gelten
([[opencivil.geotechnik.verhalten#Verhalten.festigkeiten|Verhalten.festigkeiten]]), und was ihm fehlt, damit er traegt
([[opencivil.geotechnik.verhalten#fehlende_festigkeit|fehlende_festigkeit]]) – bis 2026-12-11 stand beides je App da, im
Pfahl, im Grundbruch, in der Boeschung und in der Zeichnung des Pfahls. Der
Boden selbst ist seit 2026-12-18 ein Material ([[opencivil.material.boden]]);
das Verhalten bleibt eine Wahl des Eintrags.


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

- `DRAINIERT = ('drainiert', T('drainiert'), T("Wirksame Spannungen, mit dem Reibung…`
- `UNDRAINIERT = ('undrainiert', T('undrainiert'), T('Totale Spannungen, mit der undra…`

#### Verhalten.festigkeiten

```python
@property
def festigkeiten(self) -> Tuple[str, ...]
```

Die Kennwerte, mit denen ein Boden so traegt – in der Folge der Herleitung.

### MitFestigkeit

```python
class MitFestigkeit(Protocol)
```

Was [[opencivil.geotechnik.verhalten#fehlende_festigkeit|fehlende_festigkeit]] liest: der Boden einer Boeschung oder die
Zahlen eines Bodens, wie ein Aufbau sie hat ([[opencivil.geotechnik.verhalten#Festigkeit|Festigkeit]]).

- `verhalten: Verhalten`
- `phi_k: float`
- `c_k: float`
- `s_u: float`

### Festigkeit

```python
@dataclass(frozen=True)
class Festigkeit
```

Womit ein Boden mit einem Verhalten traegt, als Zahlen – Winkel in Grad, sonst in kPa.

- `verhalten: Verhalten`
- `phi_k: float`
- `c_k: float`
- `s_u: float`

### fehlende_festigkeit

```python
def fehlende_festigkeit(boden: MitFestigkeit, name: str, *, kohaesion_genuegt: bool=False) -> Optional[str]
```

Was dem Boden `name` fehlt, damit er mit seinem Verhalten traegt, als
Satz ohne Punkt – None, wenn ihm nichts fehlt. Drainiert braucht er
Reibung; eine Boeschung haelt auch mit Kohaesion allein
(`kohaesion_genuegt`), Grundbruch und Pfahl rechnen ohne Reibung
undrainiert. Undrainiert braucht er s_u,k. Seit 2026-12-18 sind die
Zahlen die eines Bodens, eines Materials: der Satz nennt ihn, denn
aendern muss man ihn dort – oder das Verhalten.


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
- [[opencivil.erddruck.werk]]
- [[opencivil.geotechnik.boden]]
- [[opencivil.geotechnik.fundament]]
- [[opencivil.geotechnik.gleiten]]
- [[opencivil.geotechnik.grundbruch]]
- [[opencivil.pfahl.boden]]
- [[opencivil.pfahl.pfahl]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.beispiele_boeschung]]
- [[opencivil.projekt.boden]]
- [[opencivil.projekt.fundament]]
- [[opencivil.projekt.grundbruch]]
- [[opencivil.projekt.stuetzmauer]]
- [[opencivil.stuetzmauer.bauteil]]
- [[opencivil.web.katalogdaten]]
