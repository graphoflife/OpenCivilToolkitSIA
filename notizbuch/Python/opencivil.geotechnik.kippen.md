---
erzeugt: 32030dca530a
art: modul
tags: [modul]
---
> [!abstract] opencivil/geotechnik/kippen.py
> das Kippen eines Flachfundaments auf seinem Baugrund.
> Paket [[opencivil.geotechnik]] · [Quelltext](../../opencivil/geotechnik/kippen.py)

## VERANTWORTUNG

Der Nachweis [[opencivil.geotechnik.kippen#Kippen|Kippen]]: je Kombination die Ausmitte der Last an der
Sohle gegen die Grenzausmitte, als Grenzzustand Typ 1 (SIA 267:2013,
8.5.3.6, (38), (39)). Die Regel steht in
[[opencivil.geotechnik.ausmitte|ausmitte]], wie für das Fundament aus Stahlbeton:
am Streifen \|e_b\| ≤ b/3, am Rechteck (e_b/b)² + (e_L/L)² ≤ 1/9. Ohne
Moment steht die Last mittig, und es gibt nichts nachzuweisen.

Die Kombination ist dieselbe wie für Grundbruch und Gleiten. Fürs Kippen
gehört sie nach Typ 1 gebildet (SIA 260:2013, Tabelle 1): das sagt die
Herleitung als Annahme. Seit 2026-12-18; vorher prüfte der Grundbruch das
Kippen nicht.


## EINHEITEN

SI-Basis; am Streifen je Meter.

## Inhalt

### Kippen

```python
class Kippen(Fundamentnachweis)
```

Die Ausmitte der Last an der Sohle je Kombination, höchstens die
Grenzausmitte (SIA 267:2013, 8.5.3.6): die Fuge klafft dann höchstens
bis zur Achse des Fundaments. Er liest nur die Masse, nicht den Boden.

- `THEMA = T('Kippen', zusammenhang='fundament')`
- `LANGNAME = T('Kippen des Fundaments')`
- `ART = 'KF'`
- `FELD = 'kippen'`
- `MASSE = ('b', 'L')`

#### Kippen.pruefe

```python
def pruefe(self, e: Eingaben, p: Protokoll) -> Ausfuehrung
```


## Konstanten

- `OHNE_MOMENT = T('Ohne Moment steht die Last mittig → kein Nachweis.')` – Der Satz, wo eine Kombination kein Moment hat: ihre Last steht mittig.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.geotechnik.ausmitte]]
- [[opencivil.geotechnik.fundament]]

## Gebraucht von

- [[opencivil.projekt.aufbau.grundbruch]]
