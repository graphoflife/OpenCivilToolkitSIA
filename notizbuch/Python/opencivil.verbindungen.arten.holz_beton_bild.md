---
erzeugt: c1fed70c4e5d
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

### _anker

```python
def _anker(f: 'schwellebeton.Form') -> List[float]
```

Wo im Streifen l die Anker sitzen, mm – keiner, wo Reibung hält.

### schwelle

```python
def schwelle(f: 'schwellebeton.Form') -> List[Sicht]
```

### stuetze_im_raum

```python
def stuetze_im_raum(f: 'holzstuetze.Form') -> Raumbild
```

### schwelle_im_raum

```python
def schwelle_im_raum(f: 'schwellebeton.Form') -> Raumbild
```

Wie die Ansicht: x längs der Schwelle.


## Konstanten

- `WEITER = 1.2` – Wie weit ein Holz weitergezeichnet ist, das weitergeht, mal seiner Tiefe.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.verbindungen.arten.holzstuetze]]
- [[opencivil.verbindungen.arten.schwellebeton]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.holzstuetze]]
- [[opencivil.verbindungen.arten.schwellebeton]]
