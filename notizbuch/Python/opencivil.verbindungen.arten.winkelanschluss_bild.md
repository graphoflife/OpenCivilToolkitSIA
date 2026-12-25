---
erzeugt: f2619f098b1b
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/winkelanschluss_bild.py
> Ansicht und Schnitt eines Winkelanschlusses.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/winkelanschluss_bild.py)

## VERANTWORTUNG

Aus der [[opencivil.verbindungen.arten.winkelanschluss#Form|Form]] das Bild
in den Wörtern von [[opencivil.verbindungen.zeichnung]]: oben die Ansicht
auf den Steg des Trägers, darunter der waagrechte Schnitt durch die Winkel.
Gerechnet wird hier nichts.


## ACHSEN

x wie in der Form: 0 an der Fläche des tragenden Bauteils, zum Träger hin. In
der Ansicht 0 an der Achse des Trägers, im Schnitt 0 in der Mitte seines Stegs.

## Inhalt

### bild

```python
def bild(f: 'Form') -> List[Sicht]
```

Die Ansicht und darunter der Schnitt.

### _ende

```python
def _ende(f: 'Form') -> float
```

Wo der Träger im Bild abbricht.

### raum

```python
def raum(f: 'Form') -> Raumbild
```


## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.verbindungen.arten.auflage]]
- [[opencivil.verbindungen.arten.fahnenblech_bild]]
- [[opencivil.verbindungen.arten.stirnplatte_bild]]
- [[opencivil.verbindungen.arten.winkelanschluss]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.winkelanschluss]]
