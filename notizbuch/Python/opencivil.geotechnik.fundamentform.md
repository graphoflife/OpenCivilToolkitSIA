---
erzeugt: fc2d7679c39c
art: modul
tags: [modul]
---
> [!abstract] opencivil/geotechnik/fundamentform.py
> ein Flachfundament im Grundriss: Rechteck oder Streifen.
> Paket [[opencivil.geotechnik]] · [Quelltext](../../opencivil/geotechnik/fundamentform.py)

## VERANTWORTUNG

Die Wahl [[opencivil.geotechnik.fundamentform#Fundamentform|Fundamentform]], die Grundbruch und Setzung teilen. Ein
Rechteck hat eine Breite und eine Länge; ein Streifen ist so lang, dass
seine Enden nicht zählen: L geht gegen unendlich, und gerechnet wird je
Meter Länge.

- Der Grundbruch ([[opencivil.geotechnik.grundbruch|grundbruch]]) rechnet ihn mit
  den Formfaktoren 1 – die Spalte b/L = 0 der Tabelle 9.2.13 – und dem
  Widerstand σ_f · b je Meter (Kap. 9.2.11). Kräfte stehen dann in kN/m,
  Momente in kNm/m ([[opencivil.geotechnik.fundamentform#Fundamentform.einheit|Fundamentform.einheit]]).
- Die Setzung ([[opencivil.geotechnik.setzung|setzung]]) rechnet ihn mit dem
  Grenzwert des Einflussfaktors für eine unendlich lange Rechteckfläche.

Bis 2026-12-18 gab es nur das Rechteck: ein Streifenfundament war ein sehr
langes, mit einer Länge von Hand.


## EINHEITEN

Was eine Zahl am Rechteck in kN oder kNm ist, ist sie am Streifen je Meter.

## Inhalt

### Fundamentform

```python
class Fundamentform(Wahl)
```

Rechteck oder Streifen – siehe Dateikopf.

- `RECHTECK = ('rechteck', T('Rechteck'), T('Breite und Länge zählen'))`
- `STREIFEN = ('streifen', T('Streifen', zusammenhang='fundament'), T('So lang, das…`

#### Fundamentform.streifen

```python
@property
def streifen(self) -> bool
```

#### Fundamentform.einheit

```python
def einheit(self, einheit: Einheit) -> Einheit
```

Die Einheit einer Kraft oder eines Moments an einem Fundament dieser
Form, die am Rechteck `einheit` ist: am Streifen je Meter, kN/m
statt kN. Was keine Kraft und kein Moment ist, bleibt.


## Konstanten

- `JE_METER = {KN: KN_PRO_M, KNM: KNM_PRO_M}` – Was eine Kraft oder ein Moment am Streifen ist: dasselbe je Meter Länge.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]

## Gebraucht von

- [[opencivil.geotechnik.fundament]]
- [[opencivil.geotechnik.setzung]]
- [[opencivil.projekt.aufbau.fundament]]
- [[opencivil.projekt.aufbau.stuetzmauer]]
- [[opencivil.projekt.fundament]]
- [[opencivil.projekt.grundbruch]]
- [[opencivil.projekt.setzung]]
- [[opencivil.web.grundbruchdaten]]
- [[opencivil.web.setzungsdaten]]
