---
erzeugt: 7b8e6df0b1e2
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/betonauflager_bild.py
> Ansicht und Schnitt eines ausgeklinkten Trägerendes.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/betonauflager_bild.py)

## VERANTWORTUNG

Aus der [[opencivil.verbindungen.arten.betonauflager#Form|Form]] das Bild in den
Wörtern von [[opencivil.verbindungen.zeichnung]]: die Ansicht mit dem Zugband,
der Aufhängung und den Stäben unten, daneben der Schnitt durch die Aufhängung.
Gerechnet wird hier nichts.


## ACHSEN

In mm; x zum Ende des Trägers hin, 0 an der Ausklinkung. Die Höhe null ist die
Oberfläche des Trägers.

## Inhalt

### _reihe

```python
def _reihe(f: 'Form', staebe: Zugband) -> List[float]
```

Wo die Stäbe einer Lage in der Breite liegen.

### _lagen

```python
def _lagen(f: 'Form') -> List[Tuple[Zugband, float, float, float]]
```

Je Lage ihre Stäbe, wo sie hinten und vorn enden, und die Höhe ihrer Achse.

### _buegel

```python
def _buegel(f: 'Form') -> Tuple[List[float], float, Tuple[float, float]]
```

Wo die Bügel stehen, wie dick sie sind, und von wo bis wo sie reichen.

### bild

```python
def bild(f: 'Form') -> List[Sicht]
```

### raum

```python
def raum(f: 'Form') -> Raumbild
```


## Konstanten

- `WEITER = 150.0` – Wie weit der Träger hinter dem Zugband weitergeht, mm.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.verbindungen.arten.betonauflager]]
- [[opencivil.verbindungen.fuge]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.stabwerk]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.betonauflager]]
