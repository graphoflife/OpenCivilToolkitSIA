---
erzeugt: 25bfa11ca66f
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/einspannung_bild.py
> Ansicht und Grundriss eines eingespannten Stützenfusses.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/einspannung_bild.py)

## VERANTWORTUNG

Das Bild des Stützenfusses ([[opencivil.verbindungen.arten.stuetzenfuss_bild|.stuetzenfuss_bild]]) mit den Ankern und
ihren Abständen; im Grundriss die zwei Streifen unter den Flanschen statt der
ganzen Fläche. Wie tief ein Anker reicht, zeigt es nicht: er läuft bis an den
unteren Rand des Bilds, sonst wäre daneben nichts mehr zu erkennen.

## Inhalt

### bild

```python
def bild(f: 'Form') -> List[Sicht]
```

Die Ansicht und darunter der Grundriss.

### _streifen

```python
def _streifen(f: 'Form') -> List[List[Punkt]]
```

Die Streifen unter den zwei Flanschen.

### raum

```python
def raum(f: 'Form') -> Raumbild
```


## Braucht

- [[opencivil.verbindungen.arten.einspannung]]
- [[opencivil.verbindungen.arten.stuetzenfuss_bild]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.einspannung]]
