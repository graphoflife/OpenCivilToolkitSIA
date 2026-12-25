---
erzeugt: 07d67c8c0e47
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/kreuz_bild.py
> Ansicht und Schnitt zweier gekreuzter Hölzer.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/kreuz_bild.py)

## VERANTWORTUNG

Aus der [[opencivil.verbindungen.arten.gekreuzt#Form|Form]] das Bild in den
Wörtern von [[opencivil.verbindungen.zeichnung]]: oben die Kreuzung von der
Seite, darunter der Schnitt längs des Stabs. Was hinten liegt, ist gestrichelt.
Gerechnet wird hier nichts.


## ACHSEN

Der Schnittpunkt der Achsen liegt bei null, x längs des Stabs von seinem
Hirnholz weg. In der Ansicht zeigt die zweite Achse nach oben, im Schnitt quer
durch die Hölzer.

## Inhalt

### _Masse

```python
class _Masse
```

Die Masse der Form in mm und die Ränder des zweiten Holzes.

#### _Masse.rand

```python
def rand(self, z: float, seite: int) -> float
```

Wo der linke (-1) oder rechte Rand des zweiten Holzes auf der Höhe z liegt.

#### _Masse.zweites

```python
def zweites(self) -> List[Punkt]
```

Der Umriss des zweiten Holzes.

### bild

```python
def bild(f: 'Form') -> List[Sicht]
```

Die Ansicht und darunter der Schnitt.

### _lagen

```python
def _lagen(f: 'Form') -> Tuple[List[Spanne], List[Spanne]]
```

Wo quer durch die Verbindung der Stab liegt und wo das zweite Holz, mm.

### raum

```python
def raum(f: 'Form') -> Raumbild
```


## Konstanten

- `UEBERSTAND = 70.0` – Wie weit die Hölzer hinter der Kreuzung weitergehen, mm.
- `MUTTER = 1.4` – Wie weit ein Bolzen im Schnitt über das Holz hinausreicht, mal seinem Durchmesser.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.verbindungen.arten.gekreuzt]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.gekreuzt]]
