---
erzeugt: 208f4c50f35f
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/rahmenknoten_bild.py
> Ansicht und Schnitt eines geschweissten Rahmenknotens.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/rahmenknoten_bild.py)

## VERANTWORTUNG

Aus der [[opencivil.verbindungen.arten.rahmenknoten#Form|Form]] das Bild in
den Wörtern von [[opencivil.verbindungen.zeichnung]]: oben die Ansicht auf
die Stege, darunter der Blick von oben auf den oberen Flansch des Trägers, die
Stütze geschnitten. Gerechnet wird hier nichts.


## ACHSEN

x wie in der Form, 0 an der Fläche der Stütze; lotrecht 0 an der Achse des
Trägers, im Schnitt an der Mitte der Stege.

## Inhalt

### bild

```python
def bild(f: 'Form') -> List[Sicht]
```

Die Ansicht und darunter der Schnitt.

### _dreieck

```python
def _dreieck(s: Sicht, x: float, y: float, schenkel: float, seite: float) -> None
```

Eine Kehlnaht in der Ecke (x, y), nach rechts und zur `seite` hin.

### _rippe

```python
def _rippe(f: 'Form', seite: float) -> List[Punkt]
```

Der Grundriss einer Rippe, an den Ecken zum Steg gebrochen.

### raum

```python
def raum(f: 'Form') -> Raumbild
```


## Konstanten

- `TRAEGERSTUECK = 260.0` – Wie viel vom Träger das Bild zeigt, mm.
- `BLECH_DARUEBER = 25.0` – Wie weit ein Stegblech über die Flansche des Trägers geht, nur fürs Bild, mm.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.verbindungen.arten.fahnenblech_bild]]
- [[opencivil.verbindungen.arten.rahmenknoten]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.rahmenknoten]]
