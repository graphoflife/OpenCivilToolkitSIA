---
erzeugt: 50d0cb0f41c8
art: modul
tags: [modul]
---
> [!abstract] opencivil/fundament/konstruktiv.py
> örtliche Pressung, sprödes Versagen und Mindestbewehrung.
> Paket [[opencivil.fundament]] · [Quelltext](../../opencivil/fundament/konstruktiv.py)

## VERANTWORTUNG

Die örtliche Pressung unter der Stütze oder Wand, je Kombination der
Tragsicherheit. Je Richtung oder Lage, ohne Last: sprödes Versagen und
Mindestbewehrung gegen Risse. Was gewählt ist statt nachgewiesen –
Stabenden, Abstand der Stäbe, Querbewehrung –, steht in
[[opencivil.fundament.ausbildung|.ausbildung]], die Überdeckung ist eine Eingabe.


## EINHEITEN

SI-Basis; der Streifen je Meter.

## Inhalt

### OertlichePressung

```python
class OertlichePressung(Fundamentnachweis)
```

Die Pressung unter der Stütze oder Wand (SIA 262:2025, 4.2.1.11, (32)):
N/A_c0 ≤ k_c·f_cd, mit dem Fundament als Bauteil unter ihr. Die Momente
der Stütze zählen nicht (nach Vorgabe, nicht nachgeschlagen).

- `THEMA = T('Örtliche Pressung')`
- `ART = 'kc'`
- `FELD = 'oertliche_pressung'`

#### OertlichePressung.vorweg

```python
def vorweg(self, e, p, b) -> Any
```

#### OertlichePressung.ein_teil

```python
def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang
```

### SproedesVersagen

```python
class SproedesVersagen(Fundamentnachweis)
```

Sprödes Versagen (SIA 262:2025, 4.3.1.2) je Richtung: der Biegewiderstand
am Anschnitt mindestens das Rissmoment des Querschnitts dort, mit
f_ct,eff nach (99), (100) und t = h/3.

- `THEMA = T('Sprödes Versagen')`
- `ART = 'SV'`
- `FELD = 'sproede'`

#### SproedesVersagen.ein_teil

```python
def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang
```

### Mindestbewehrung

```python
class Mindestbewehrung(Fundamentnachweis)
```

Mindestbewehrung gegen Risse je Lage (SIA 262:2025, 4.4.2.3): die Kraft,
die die gezogene Hälfte beim Reissen abgibt, mit der rissaktiven Dicke
höchstens 0.5 m wie bei massigen Bauteilen (4.4.2.3.7), gegen die
Bewehrung unter der zulässigen Spannung der Anforderung (Tabelle 17).

- `THEMA = T('Mindestbewehrung gegen Risse')`
- `ART = 'MB'`
- `FELD = 'mindestbewehrung'`

#### Mindestbewehrung.ein_teil

```python
def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang
```

#### Mindestbewehrung.vorweg

```python
def vorweg(self, e, p, b) -> Any
```


## Konstanten

- `REFERENZ_SPROEDE = 'SIA 262:2025, 4.3.1.2'`

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.sprache]]
- [[opencivil.fundament.gemeinsam]]
- [[opencivil.fundament.geometrie]]
- [[opencivil.fundament.herleitung]]
- [[opencivil.fundament.schnitte]]
- [[opencivil.nachweis.mindestbewehrung]]
- [[opencivil.nachweis.oertliche_pressung]]
- [[opencivil.nachweis.rissgroessen]]

## Gebraucht von

- [[opencivil.fundament.nachweise]]

## Formeln aus diesem Modul

- [[Beiwert der örtlichen Pressung]] · `OertlichePressung.ein_teil`
- [[Erhöhte Druckfestigkeit]] · `OertlichePressung.ein_teil`
- [[Kraft der Bewehrung]] · `Mindestbewehrung.ein_teil`
- [[Pressung unter der Stütze]] · `OertlichePressung.ein_teil`
- [[Rissaktive Dicke]] · `Mindestbewehrung.ein_teil`
- [[Risskraft]] · `Mindestbewehrung.ein_teil`
- [[Rissmoment]] · `SproedesVersagen.ein_teil`
- [[Seite der Verteilfläche]] · `OertlichePressung.ein_teil`
