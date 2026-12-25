---
erzeugt: 05b49b41c02c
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

### _ende

```python
def _ende(f: 'Form') -> float
```

Wo der Träger im Bild abbricht.

### traeger_von_der_seite

```python
def traeger_von_der_seite(s: Sicht, traeger: 'Traegerende', x: float, ende: float) -> None
```

Der Träger ab `x` in der Ansicht, mit seinen Flanschen und seiner Ausklinkung, mm.


## Konstanten

- `ECKRADIUS = 10.0` – Der Radius der Ecke einer Ausklinkung, nur fürs Bild, mm.
- `UEBERSTAND = 70.0` – Wie weit der Träger über das Blech hinaus und das tragende Bauteil über den Träger steht, mm.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.arten.traegerende]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.arten.knotenblech_bild]]
- [[opencivil.verbindungen.arten.profilstoss_bild]]
- [[opencivil.verbindungen.arten.rahmenknoten_bild]]
- [[opencivil.verbindungen.arten.stirnplatte_bild]]
- [[opencivil.verbindungen.arten.winkelanschluss_bild]]
