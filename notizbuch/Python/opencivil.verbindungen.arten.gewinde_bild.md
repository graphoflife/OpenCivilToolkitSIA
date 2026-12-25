---
erzeugt: e6066ebb2882
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/gewinde_bild.py
> schräge Schrauben zwischen zwei Trägern.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/gewinde_bild.py)

## VERANTWORTUNG

Aus der [[opencivil.verbindungen.arten.vollgewinde#Form|Form]] das Bild in den
Wörtern von [[opencivil.verbindungen.zeichnung]]: oben die Ansicht des
Nebenträgers mit dem Hauptträger im Schnitt, darunter der Blick auf die Fuge
mit den Schrauben, die durch sie gehen. Gerechnet wird hier nichts.


## ACHSEN

In mm. Die Mitte der Schrauben in der Fuge liegt bei null; in der Ansicht geht
x in den Nebenträger hinein, auf der Fuge quer zu ihm.

## Inhalt

### bild

```python
def bild(f: 'Form') -> List[Sicht]
```

Die Ansicht und darunter die Fuge.

### _haupt

```python
def _haupt(f: 'Form') -> Tuple[float, float]
```

Die Unter- und die Oberkante des Hauptträgers.

### raum

```python
def raum(f: 'Form') -> Raumbild
```


## Konstanten

- `UEBERSTAND = 80.0` – Wie weit ein Holz hinter den Schrauben weitergezeichnet ist, mm.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.verbindungen.arten.vollgewinde]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.vollgewinde]]
