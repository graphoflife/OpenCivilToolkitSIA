---
erzeugt: f694b5ed0f6f
art: modul
tags: [modul]
---
> [!abstract] opencivil/fundament/konstruktiv.py
> örtliche Pressung und konstruktive Regeln.
> Paket [[opencivil.fundament]] · [Quelltext](../../opencivil/fundament/konstruktiv.py)

## VERANTWORTUNG

Die örtliche Pressung unter der Stütze oder Wand, je Kombination der
Tragsicherheit. Je Richtung oder Lage, ohne Last: sprödes Versagen,
Mindestbewehrung gegen Risse, Stababstand, Querbewehrung, Überdeckung und
Verankerung am Rand.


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

### Stababstand

```python
class Stababstand(Fundamentnachweis)
```

Der Abstand der Stäbe je Lage: höchstens 1.2·h und 300 mm (SIA 262:2025, 5.5.3.1).

- `THEMA = T('Stababstand')`
- `ART = 's'`
- `FELD = 'stababstand'`

#### Stababstand.ein_teil

```python
def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang
```

### Querbewehrung

```python
class Querbewehrung(Fundamentnachweis)
```

Die Bewehrung quer zur anderen mindestens 20 % von ihr (SIA 262:2025,
5.5.3.2) – beim Streifen die Längsbewehrung gegen die Querbewehrung.

- `THEMA = T('Querbewehrung')`
- `ART = 'q'`
- `FELD = 'querbewehrung'`

#### Querbewehrung.ein_teil

```python
def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang
```

### Ueberdeckung

```python
class Ueberdeckung(Fundamentnachweis)
```

Die Überdeckung unten gegen den Boden (SIA 262:2025, 5.2.2.5; Tabelle 18).

- `THEMA = T('Überdeckung')`
- `ART = 'c'`
- `FELD = 'ueberdeckung'`

#### Ueberdeckung.ein_teil

```python
def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang
```

### Verankerung

```python
class Verankerung(Fundamentnachweis)
```

Die Verankerung der unteren Bewehrung am Rand je Richtung: sie beginnt
2.5·d_v jenseits des Nachweisschnitts des Durchstanzens, 3·d_v vom Rand
der Stütze (SIA 262:2025, 5.5.3.7; beim Streifen sinngemäss, 4.3.2.2),
und reicht bis vor den Rand. Nötig ist l_bd nach (108) mit σ_sd = f_yd,
mit Endhaken 15·Ø weniger (5.2.5.8); aufgebogen zählt der lotrechte
Schenkel dazu. Den Querdruck der Pressung rechnet der Nachweis nicht an
(nach Vorgabe, nicht nachgeschlagen).

- `THEMA = T('Verankerung')`
- `ART = 'lb'`
- `FELD = 'verankerung'`

#### Verankerung.ein_teil

```python
def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang
```


## Konstanten

- `REFERENZ_SPROEDE = 'SIA 262:2025, 4.3.1.2'`
- `REFERENZ_ANKER = 'SIA 262:2025, 5.5.3.7'`

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.sprache]]
- [[opencivil.fundament.gemeinsam]]
- [[opencivil.fundament.geometrie]]
- [[opencivil.fundament.herleitung]]
- [[opencivil.fundament.schnitte]]
- [[opencivil.nachweis.konstruktive_regeln]]
- [[opencivil.nachweis.mindestbewehrung]]
- [[opencivil.nachweis.oertliche_pressung]]
- [[opencivil.nachweis.rissgroessen]]
- [[opencivil.nachweis.ueberdeckung]]
- [[opencivil.nachweis.verankerung]]
- [[opencivil.querschnitt.platte]]

## Gebraucht von

- [[opencivil.fundament.nachweise]]

## Formeln aus diesem Modul

- [[Beginn der Verankerung]] · `Verankerung.ein_teil`
- [[Beiwert der örtlichen Pressung]] · `OertlichePressung.ein_teil`
- [[Erhöhte Druckfestigkeit]] · `OertlichePressung.ein_teil`
- [[Gerade Länge der Verankerung]] · `Verankerung.ein_teil`
- [[Grösster Stababstand]] · `Stababstand.ein_teil`
- [[Kraft der Bewehrung]] · `Mindestbewehrung.ein_teil`
- [[Lichter Abstand]] · `Verankerung.ein_teil`
- [[Mindestens quer]] · `Querbewehrung.ein_teil`
- [[Pressung unter der Stütze]] · `OertlichePressung.ein_teil`
- [[Rissaktive Dicke]] · `Mindestbewehrung.ein_teil`
- [[Risskraft]] · `Mindestbewehrung.ein_teil`
- [[Rissmoment]] · `SproedesVersagen.ein_teil`
- [[Seite der Verteilfläche]] · `OertlichePressung.ein_teil`
- [[Überdeckung unter der Lage]] · `Verankerung.ein_teil`
- [[Vorhandene Länge]] · `Verankerung.ein_teil`
