---
erzeugt: a8b20eac955f
art: modul
tags: [modul]
---
> [!abstract] opencivil/fundament/querkraft.py
> die Querkraft ohne Bügel in einem Fundament.
> Paket [[opencivil.fundament]] · [Quelltext](../../opencivil/fundament/querkraft.py)

## VERANTWORTUNG

Je Kombination der Tragsicherheit und je Richtung die Querkraft ab d_v/2
vom Anschnitt; am Streifen in einer Bodenplatte die Querkraft der Platte.


## EINHEITEN

SI-Basis; der Streifen je Meter.

## Inhalt

### Querkraft

```python
class Querkraft(Fundamentnachweis)
```

Querkraft ohne Bügel je Richtung (SIA 262:2025, 4.3.3.2): der erste
Schnitt d_v/2 vom Anschnitt, beim Anzug weitere bis zum Rand, je mit der
Dehnung aus dem Moment am Schnitt (39).

- `THEMA = T('Querkraft')`
- `ART = 'V'`
- `FELD = 'querkraft'`

#### Querkraft.vorweg

```python
def vorweg(self, e, p, b) -> Wert
```

#### Querkraft.ein_teil

```python
def ein_teil(self, e, p, w, b, teil, k_g) -> Fallausgang
```

#### Querkraft._dehnung

```python
@staticmethod
def _dehnung(p: Protokoll, w: Zwischenwerte, e: Eingaben, stelle: schnitte.Querkraftstelle, streifen: bool) -> Wert
```

ε_v aus dem Moment am Schnitt (39), plastisch (41) – mit den Momenten je Meter.

### QuerkraftPlatte

```python
class QuerkraftPlatte(Fundamentnachweis)
```

Am Streifen in einer Bodenplatte die Querkraft der Platte neben der
Vertiefung, sinngemäss wie Figur 24c: der Schnitt 0.5·d_v innerhalb der
einspringenden Ecke, die Last gleichmässig über die Einzugsbreite, ε_v
nach Stufe 1 (38) (nach Vorgabe, nicht nachgeschlagen).

- `THEMA = T('Querkraft der Bodenplatte')`
- `ART = 'VP'`
- `FELD = 'querkraft_platte'`

#### QuerkraftPlatte.vorweg

```python
def vorweg(self, e, p, b) -> Wert
```

#### QuerkraftPlatte.ein_teil

```python
def ein_teil(self, e, p, w, b, teil, k_g) -> Fallausgang
```


## Konstanten

- `REFERENZ_SCHNITT_V = 'SIA 262:2025, 4.3.3.2.1'`

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.fundament.gemeinsam]]
- [[opencivil.fundament.herleitung]]
- [[opencivil.fundament.schnitte]]
- [[opencivil.nachweis.querkraft_ohne_buegel]]

## Gebraucht von

- [[opencivil.fundament.nachweise]]

## Formeln aus diesem Modul

- [[Dehnung der Bewehrung]] · `Querkraft._dehnung`
- [[Dehnung der Bewehrung]] · `QuerkraftPlatte.ein_teil`
- [[Pressung über die Einzugsbreite]] · `QuerkraftPlatte.ein_teil`
- [[Querkraft in der Platte]] · `QuerkraftPlatte.ein_teil`
- [[Querkraftwiderstand über die Breite]] · `Querkraft.ein_teil`
