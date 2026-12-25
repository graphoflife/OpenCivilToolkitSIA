---
erzeugt: ddce88e317af
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/konsole_bild.py
> Ansicht und Grundriss einer Konsole aus Beton.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/konsole_bild.py)

## VERANTWORTUNG

Aus der [[opencivil.verbindungen.arten.konsole#Form|Form]] das Bild in den
Wörtern von [[opencivil.verbindungen.zeichnung]]: die Ansicht mit dem Zugband
und der Achse der Strebe, darunter der Grundriss mit den Stäben. Gerechnet wird
hier nichts.


## ACHSEN

In mm; x von der Stütze weg, 0 am Anschnitt. Die Höhe null ist die Oberfläche
der Konsole.

## Inhalt

### _stab

```python
def _stab(f: 'Form') -> Tuple[float, float, float]
```

Wo ein Stab hinten und vorn endet, und die Höhe seiner Achse.

### _reihe

```python
def _reihe(f: 'Form') -> List[float]
```

Wo die Stäbe in der Breite liegen.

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
- [[opencivil.verbindungen.arten.konsole]]
- [[opencivil.verbindungen.fuge]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.konsole]]
