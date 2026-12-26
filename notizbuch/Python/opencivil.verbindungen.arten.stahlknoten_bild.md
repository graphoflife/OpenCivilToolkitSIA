---
erzeugt: 6832136a9f87
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/stahlknoten_bild.py
> Ansichten eines Knotens mit mehreren Anschlüssen.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/stahlknoten_bild.py)

## VERANTWORTUNG

Die Bilder der Anschlüsse eines [[opencivil.verbindungen.arten.stahlknoten#Form|Form]]
an ihren Platz gerückt, an eine einzige Stütze: die Ansicht auf ihren Steg, mit
denen links und rechts, und die auf ihren Flansch, mit denen vorn und hinten.
Gerechnet wird hier nichts.


## ACHSEN

x nach rechts, y vom Betrachter der ersten Ansicht weg, z nach oben; null in der
Achse der Stütze. In der zweiten Ansicht schaut man von rechts: vorn liegt links.

## Inhalt

### _hoehen

```python
def _hoehen(f: 'Form') -> Tuple[float, float]
```

Von wo bis wo das Bild die Stütze zeigt, mm.

### _am_platz

```python
def _am_platz(f: 'Form', g: 'Glied') -> Callable[[Sequence[float]], Punkt]
```

Ein Punkt der Ansicht des Anschlusses: von der Achse der Stütze weg und lotrecht.

### bild

```python
def bild(f: 'Form') -> List[Sicht]
```

Nur die Ansichten, in denen etwas an der Stütze hängt – ohne Anschluss die erste.

### raum

```python
def raum(f: 'Form') -> Raumbild
```

Eine Stütze, und daran die Körper jedes Anschlusses ohne die seine.


## Konstanten

- `UEBER_DEM_ENDE = 20.0` – Wie weit eine Stütze, die am Knoten endet, über den obersten Anschluss reicht, nur fürs Bild, mm.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.verbindungen.arten.fahnenblech_bild]]
- [[opencivil.verbindungen.arten.stahlknoten]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.stuetzenknoten]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.stahlknoten]]
