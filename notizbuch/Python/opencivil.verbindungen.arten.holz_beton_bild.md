---
erzeugt: 651ca28ddefc
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/holz_beton_bild.py
> Ansicht und Grundriss eines Holzes auf Beton.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/holz_beton_bild.py)

## VERANTWORTUNG

Aus den Formen von [[opencivil.verbindungen.arten.holzstuetze|.holzstuetze]] und [[opencivil.verbindungen.arten.schwellebeton|.schwellebeton]] das Bild in
den Wörtern von [[opencivil.verbindungen.zeichnung]]: eine Stütze in Ansicht
und Grundriss, eine Schwelle im Schnitt und in der Ansicht mit ihren Ankern.
Ein Stützenschuh ist nicht gezeichnet: seine Form kennt nur sein Datenblatt.
Gerechnet wird hier nichts.


## ACHSEN

In mm. Die Oberfläche des Betons liegt auf der Höhe null.

## Inhalt

### stuetze

```python
def stuetze(f: 'holzstuetze.Form') -> List[Sicht]
```

### schwelle

```python
def schwelle(f: 'schwellebeton.Form') -> List[Sicht]
```


## Konstanten

- `WEITER = 1.2` – Wie weit ein Holz weitergezeichnet ist, das weitergeht, mal seiner Tiefe.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.verbindungen.arten.holzstuetze]]
- [[opencivil.verbindungen.arten.schwellebeton]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.holzstuetze]]
- [[opencivil.verbindungen.arten.schwellebeton]]
