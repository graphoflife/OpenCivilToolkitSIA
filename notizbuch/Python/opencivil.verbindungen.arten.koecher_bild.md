---
erzeugt: 8a83a210eea8
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/koecher_bild.py
> Schnitt und Grundriss einer Stütze im Köcher.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/koecher_bild.py)

## VERANTWORTUNG

Aus dem [[opencivil.verbindungen.koecher#Koecher|Koecher]] das Bild in den Wörtern
von [[opencivil.verbindungen.zeichnung]]: der Schnitt in der Richtung der
Querkraft, daneben der Köcher von oben. Gerechnet wird hier nichts.


## ACHSEN

In mm; x in der Richtung der Querkraft ab der Mitte der Stütze, y quer dazu,
die Höhe null ist der obere Rand des Köchers.

## Inhalt

### _ringhoehen

```python
def _ringhoehen(k: Koecher) -> List[float]
```

Wo die Ringe liegen: im oberen Drittel, und bei glatter Schalung auch im unteren.

### _ring

```python
def _ring(k: Koecher) -> Tuple[float, float]
```

Wie weit die Achse eines Rings von der Mitte liegt, in x und in y.

### _senkrechte

```python
def _senkrechte(k: Koecher) -> Tuple[float, List[float]]
```

Wo die senkrechten Stäbe einer Seite stehen: ihr x und je Stab sein y, innen an den Ringen.

### bild

```python
def bild(k: Koecher) -> List[Sicht]
```

### raum

```python
def raum(k: Koecher) -> Raumbild
```


## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.verbindungen.koecher]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.koecher]]
