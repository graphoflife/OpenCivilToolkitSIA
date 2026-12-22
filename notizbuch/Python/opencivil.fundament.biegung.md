---
erzeugt: 5dd7ca45b7d8
art: modul
tags: [modul]
---
> [!abstract] opencivil/fundament/biegung.py
> die Biegung eines Fundaments aus Stahlbeton.
> Paket [[opencivil.fundament]] · [Quelltext](../../opencivil/fundament/biegung.py)

## VERANTWORTUNG

Je Kombination der Tragsicherheit und je Richtung die Biegung
([[opencivil.fundament.schnitte|.schnitte]]), dazu die obere Bewehrung, wo die Fuge klafft: sie trägt
das Gewicht über dem abgehobenen Teil, mit γ_G,sup und gleichmässig
verteilt (nach Vorgabe, nicht nachgeschlagen). Je Richtung, ohne Last, die
Druckzonenhöhe.


## EINHEITEN

SI-Basis; der Streifen je Meter.

## Inhalt

### Biegung

```python
class Biegung(Fundamentnachweis)
```

Biegung am Anschnitt je Richtung, beim Anzug dazu auf der Schräge
([[opencivil.fundament.schnitte#biegung|.schnitte.biegung]]): das Moment der Pressung jenseits des
Schnitts gegen den Biegewiderstand der unteren Bewehrung.

- `THEMA = T('Biegung')`
- `ART = 'M'`
- `FELD = 'biegung'`

#### Biegung.ein_teil

```python
def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang
```

### druckzone_schreiben

```python
def druckzone_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, x_si: float, d: Wert) -> Fallausgang
```

Die Druckzonenhöhe `x_si` am Anschnitt gegen ihre Grenze (SIA 262:2025, 4.1.4.2.5).

### Druckzonenhoehe

```python
class Druckzonenhoehe(Fundamentnachweis)
```

Die Druckzonenhöhe am Anschnitt je Richtung: x/d ≤ 0.35·435/f_yd (SIA 262:2025, 4.1.4.2.5).

- `THEMA = T('Druckzonenhöhe')`
- `ART = 'x/d'`
- `FELD = 'druckzone'`

#### Druckzonenhoehe.ein_teil

```python
def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang
```

### ObereBewehrung

```python
class ObereBewehrung(Fundamentnachweis)
```

Wo die Fuge klafft, hängt das Gewicht über dem abgehobenen Teil am
Fundament: die obere Bewehrung trägt es als Kragarm vom Anschnitt, mit
γ_G,sup, gleichmässig über die Sohle verteilt (nach Vorgabe, nicht
nachgeschlagen). Die Fuge zählt mit dem Gewicht unter γ_G,inf, wo sie
am weitesten klafft. Ohne obere Bewehrung ist der Nachweis nicht
erfüllt. Klafft sie nicht jenseits des Anschnitts, stellt sich die
Frage nicht: keine Zeile in der Zusammenfassung (Benutzer, 2026-12-21).

- `THEMA = T('Obere Bewehrung')`
- `LANGNAME = T('Biegung oben')`
- `ART = 'Mo'`
- `FELD = 'oben'`

#### ObereBewehrung.ein_teil

```python
def ein_teil(self, e, p, w, b, teil, vorweg) -> Optional[Fallausgang]
```


## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.fundament.bauteil]]
- [[opencivil.fundament.gemeinsam]]
- [[opencivil.fundament.geometrie]]
- [[opencivil.fundament.herleitung]]
- [[opencivil.fundament.schnitte]]
- [[opencivil.nachweis.duktilitaet]]
- [[opencivil.nachweis.groessen]]

## Gebraucht von

- [[opencivil.fundament.nachweise]]
- [[opencivil.stuetzmauer.beton]]

## Formeln aus diesem Modul

- [[Bezogene Druckzonenhöhe]] · `druckzone_schreiben`
- [[Gewicht je Fläche]] · `ObereBewehrung.ein_teil`
- [[Moment oben am Anschnitt]] · `ObereBewehrung.ein_teil`
- [[Statische Höhe oben]] · `ObereBewehrung.ein_teil`
