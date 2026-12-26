---
erzeugt: 8662ef80ad58
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/freierknoten_bild.py
> Ansichten eines selbst zusammengesetzten Knotens.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/freierknoten_bild.py)

## VERANTWORTUNG

Die Wände der Teile, die Nähte und die Schrauben einer
[[opencivil.verbindungen.arten.freierknoten#Form|Form]] von vorn und von oben, als
Umrisse ihrer Quader, was hinten liegt zuerst; und als Körper im Raum. Gerechnet wird
hier nichts.

## Inhalt

### _ecken

```python
def _ecken(t: Teil, w: Wand) -> List[Vektor]
```

Die acht Ecken einer Wand, mm.

### _huelle

```python
def _huelle(punkte: Sequence[Punkt]) -> List[Punkt]
```

Der Umriss um Punkte einer Ebene.

### bild

```python
def bild(f: 'Form') -> List[Sicht]
```

Von vorn und von oben – ohne Teile keine.

### _naehte

```python
def _naehte(f: 'Form', n: Naht) -> List[Tuple[List[Vektor], Vektor]]
```

Je Naht das Dreieck an ihrem Anfang und wohin sie läuft, mm.

### _schrauben

```python
def _schrauben(f: 'Form', g: Schraubengruppe) -> List[Tuple[Vektor, Vektor]]
```

Je Schraube, von wo bis wo sie klemmt, mm.

### raum

```python
def raum(f: 'Form') -> Raumbild
```


## Konstanten

- `MM = 1000.0`

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.verbindungen.arten.freierknoten]]
- [[opencivil.verbindungen.frei.bausteine]]
- [[opencivil.verbindungen.frei.fugen]]
- [[opencivil.verbindungen.frei.raum]]
- [[opencivil.verbindungen.frei.teile]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.freierknoten]]
