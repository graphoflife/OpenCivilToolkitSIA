---
erzeugt: c0fa7a760301
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/ankerplatte_bild.py
> Schnitt und Ansicht einer Ankerplatte.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/ankerplatte_bild.py)

## VERANTWORTUNG

Aus der [[opencivil.verbindungen.arten.ankerplatte#Form|Form]] das Bild in den
Wörtern von [[opencivil.verbindungen.zeichnung]]: der Schnitt längs des Blechs,
daneben die Platte von vorn. Gerechnet wird hier nichts.


## ACHSEN

In mm; x von der Oberfläche des Betons weg, z ab der Mitte der Platte nach oben.

## Inhalt

### _beton

```python
def _beton(f: 'Form') -> Tuple[float, float, float]
```

Wie weit der Beton nach oben, nach unten und zur Seite gezeichnet ist.

### bild

```python
def bild(f: 'Form') -> List[Sicht]
```

### raum

```python
def raum(f: 'Form') -> Raumbild
```


## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.verbindungen.arten.ankerplatte]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.ankerplatte]]
