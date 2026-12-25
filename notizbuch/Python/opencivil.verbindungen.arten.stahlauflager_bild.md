---
erzeugt: 7af5e5fff30b
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/stahlauflager_bild.py
> Ansicht und Grundriss eines Stahlträgers auf Beton.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/stahlauflager_bild.py)

## VERANTWORTUNG

Aus der [[opencivil.verbindungen.arten.stahlauflager#Form|Form]] das Bild in
den Wörtern von [[opencivil.verbindungen.zeichnung]]: oben die Ansicht,
darunter der Grundriss mit der Fläche, die unter der Platte drückt – sobald
gerechnet ist, wie breit sie ist. Gerechnet wird hier nichts.


## ACHSEN

In mm; x längs des Trägers, 0 am hinteren Rand der Lagerplatte, das Feld
rechts. Die Oberfläche des Betons liegt auf der Höhe null.

## Inhalt

### _beton

```python
def _beton(f: 'Form') -> Tuple[Tuple[float, float], float, float]
```

Der Beton längs des Trägers, halb so breit und so tief, wie er gezeichnet ist.

### _traeger

```python
def _traeger(f: 'Form') -> Tuple[Tuple[float, float], float]
```

Von wo bis wo der Träger gezeichnet ist, und die Höhe seiner Unterkante.

### bild

```python
def bild(f: 'Form') -> List[Sicht]
```

Die Ansicht und darunter der Grundriss.

### raum

```python
def raum(f: 'Form') -> Raumbild
```


## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.verbindungen.arten.stahlauflager]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.stahlauflager]]
