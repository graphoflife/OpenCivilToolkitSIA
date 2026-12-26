---
erzeugt: d4ce67ef4150
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/knotenblech_bild.py
> Ansicht und Schnitt eines Stabs am Knotenblech.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/knotenblech_bild.py)

## VERANTWORTUNG

Aus der [[opencivil.verbindungen.arten.knotenblech#Form|Form]] das Bild in
den Wörtern von [[opencivil.verbindungen.zeichnung]]: oben die Ansicht auf
das Blech, der Stab davor; darunter der Schnitt längs der Schrauben.
Gerechnet wird hier nichts.


## ACHSEN

x wie in der Form, längs des Stabs; in der Ansicht 0 auf der Systemlinie, im
Schnitt 0 in der Mitte des Blechs.

## Inhalt

### bild

```python
def bild(f: 'Form') -> List[Sicht]
```

Die Ansicht und darunter der Schnitt.

### raum

```python
def raum(f: 'Form') -> Raumbild
```


## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.verbindungen.arten.blechform_bild]]
- [[opencivil.verbindungen.arten.fahnenblech_bild]]
- [[opencivil.verbindungen.arten.knotenblech]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.knotenblech]]
