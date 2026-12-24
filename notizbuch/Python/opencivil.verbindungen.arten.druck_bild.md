---
erzeugt: 303052b25677
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/druck_bild.py
> Ansicht und Schnitt, wo Holz auf Holz drückt.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/druck_bild.py)

## VERANTWORTUNG

Aus den Formen von [[opencivil.verbindungen.arten.schwelle|.schwelle]] und [[opencivil.verbindungen.arten.holzauflager|.holzauflager]] das Bild in den
Wörtern von [[opencivil.verbindungen.zeichnung]]: oben die Ansicht, darunter
der Schnitt durch die Fuge. Gerechnet wird hier nichts.


## ACHSEN

In mm. Die Fuge liegt auf der Höhe null.

## Inhalt

### schwelle

```python
def schwelle(f: '_schwelle.Form') -> List[Sicht]
```

### auflager

```python
def auflager(f: 'holzauflager.Form') -> List[Sicht]
```


## Konstanten

- `WEITER = 1.2` – Wie weit ein Holz weitergezeichnet ist, das weitergeht, mal seiner Höhe.
- `FUGE = 6.0` – Wie dick die Fläche gezeichnet ist, die drückt, mm.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.verbindungen.arten.holzauflager]]
- [[opencivil.verbindungen.arten.schwelle]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.holzauflager]]
- [[opencivil.verbindungen.arten.schwelle]]
