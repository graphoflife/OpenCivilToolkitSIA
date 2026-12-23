---
erzeugt: 989c5c6beee3
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/fahnenblech_bild.py
> Ansicht und Schnitt eines Fahnenblechs.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/fahnenblech_bild.py)

## VERANTWORTUNG

Aus der [[opencivil.verbindungen.arten.fahnenblech#Form|Form]] das Bild in
den Wörtern von [[opencivil.verbindungen.zeichnung]]: oben die Ansicht
auf den Steg des Trägers, darunter der waagrechte Schnitt durch das Blech.
Das Blech liegt in der Ansicht vorn. Gerechnet wird hier nichts.


## ACHSEN

x wie in der Form: 0 an der Fläche, an der das Blech angeschweisst ist, zum
Träger hin. In der Ansicht 0 an der Achse des Trägers, im Schnitt 0 in der
Mitte seines Stegs.

## Inhalt

### bild

```python
def bild(f: 'Form') -> List[Sicht]
```

Die Ansicht und darunter der Schnitt.

### _umriss

```python
def _umriss(name: str, x: float, y: float, drehung: int=0) -> List[Punkt]
```

Der Umriss eines Profils, seine Mitte bei (x, y).

### _ende

```python
def _ende(f: 'Form') -> float
```

Wo der Träger im Bild abbricht.


## Konstanten

- `UEBERSTAND = 70.0` – Wie weit der Träger über das Blech hinaus und das tragende Bauteil über den Träger steht, mm.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.stahlprofile.lage]]
- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.fahnenblech]]
