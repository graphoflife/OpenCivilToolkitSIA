---
erzeugt: 0f2b15488806
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/fuge_bild.py
> Schnitt und Aufsicht einer Fuge zwischen zwei Betonen.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/fuge_bild.py)

## VERANTWORTUNG

Aus der [[opencivil.verbindungen.arten.fuge#Form|Form]] das Bild in den
Wörtern von [[opencivil.verbindungen.zeichnung]]: der Schnitt durch die
Dicke mit den Stäben und, wo sie gestossen sind, der Bewehrung daneben;
darunter die Fuge von oben. Gerechnet wird hier nichts.


## ACHSEN

x in der Richtung von V, 0 in der Mitte der Dicke. Im Schnitt 0 in der Fuge.

## Inhalt

### bild

```python
def bild(f: 'Form') -> List[Sicht]
```

### _achsen

```python
def _achsen(f: 'Form') -> List[float]
```

Wo in der Dicke eine Lage steht, mm.


## Konstanten

- `OHNE_STAEBE = 250.0` – Wie hoch der Beton über und unter einer Fuge ohne Stäbe gezeichnet ist, mm.
- `HAKEN = 8.0` – Wie lang ein Haken gezeichnet ist, in Durchmessern.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.verbindungen.arten.fuge]]
- [[opencivil.verbindungen.fuge]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.fuge]]
