---
erzeugt: f05edfdc994a
art: modul
tags: [modul]
---
> [!abstract] opencivil/fundament/baugrund.py
> die Nachweise eines Fundaments am Baugrund.
> Paket [[opencivil.fundament]] · [Quelltext](../../opencivil/fundament/baugrund.py)

## VERANTWORTUNG

Mit der Ausmitte an der Sohle ([[opencivil.geotechnik.ausmitte]]):

- Kippen, je Kombination der Tragsicherheit, mit γ_G,inf nach Typ 1;
- Kern, je Kombination des Gebrauchs: die Fuge klafft nicht;
- Steifigkeit, je Richtung: nur ein steifes Fundament drückt eben. Ob es
  starr ist, fragt auch die Setzung, die das Fundament der App bindet
  ([[opencivil.fundament.baugrund#starr|starr]]): dieselbe Zahl K, dieselbe Grenze.


## EINHEITEN

SI-Basis; der Streifen je Meter.

## Inhalt

### Kippen

```python
class Kippen(Fundamentnachweis)
```

Kippen als Grenzzustand Typ 1 (SIA 267:2013, 8.5.3.6): die Ausmitte an
der Sohle höchstens die doppelte Kernweite – mit dem Gewicht unter
γ_G,inf nach Typ 1 (SIA 260:2013, Tabelle 1). Die Lasten der Stütze
nimmt der Nachweis, wie die Kombination sie gibt.

- `THEMA = T('Kippen', zusammenhang='fundament')`
- `LANGNAME = T('Kippen des Fundaments')`
- `ART = 'KF'`
- `FELD = 'kippen'`

#### Kippen.vorweg

```python
def vorweg(self, e, p, b) -> None
```

#### Kippen.ein_teil

```python
def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang
```

### Kern

```python
class Kern(Fundamentnachweis)
```

Im Gebrauch liegt die Resultierende im Kern (SIA 267:2013, 8.5.4.7): die Fuge klafft nicht.

- `THEMA = T('Resultierende im Kern')`
- `ART = 'KW'`
- `FELD = 'kern'`

#### Kern.ein_teil

```python
def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang
```

### _ausmitte

```python
def _ausmitte(p: Protokoll, w: Zwischenwerte, e: Eingaben, b: Fundamentbefund, s, schreiben, titel: str) -> Fallausgang
```

Die Ausmitte an der Sohle gegen ihre Grenze – Kippen oder Kern.

### Steifigkeit

```python
class Steifigkeit(Fundamentnachweis)
```

Ob das Fundament gegenüber dem Boden steif ist, je Richtung: K ≥ 0.1
(Buch, Kap. 11.3). Nur dann gilt die ebene Pressung, mit der alles
andere rechnet. Beim Anzug zählt die mittlere Dicke V_F/A (nach
Vorgabe, nicht nachgeschlagen).

- `THEMA = T('Steifigkeit')`
- `LANGNAME = T('Steifigkeit gegenüber dem Boden')`
- `ART = 'K'`
- `FELD = 'steifigkeit'`

#### Steifigkeit.ein_teil

```python
def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang
```

### dicke_der_steifigkeit

```python
def dicke_der_steifigkeit(b: Fundamentbefund) -> float
```

Die Dicke d in K, in m: h, beim Anzug die mittlere Dicke V_F/A (nach Vorgabe).

### starr

```python
def starr(b: Fundamentbefund, E: float, M_E: float) -> bool
```

Ob das Fundament in jeder Richtung starr ist, K ≥ 0.1 (Kap. 11.3) – wie
der Nachweis [[opencivil.fundament.baugrund#Steifigkeit|Steifigkeit]] rechnet, in SI: `E` des Betons,
`M_E` des Bodens unter der Sohle. Der Streifen nur quer: längs ist er
endlos. So rechnet die Setzung, die das Fundament bindet, starr oder
schlaff ([[opencivil.projekt.aufbau.fundament]]).


## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.fundament.bauteil]]
- [[opencivil.fundament.gemeinsam]]
- [[opencivil.fundament.geometrie]]
- [[opencivil.fundament.herleitung]]
- [[opencivil.fundament.pressung]]
- [[opencivil.geotechnik.ausmitte]]
- [[opencivil.querschnitt.platte]]

## Gebraucht von

- [[opencivil.fundament.nachweise]]
- [[opencivil.projekt.aufbau.fundament]]

## Formeln aus diesem Modul

- [[Relative Steifigkeit]] · `Steifigkeit.ein_teil`
