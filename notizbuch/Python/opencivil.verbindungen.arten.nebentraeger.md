---
erzeugt: 00b3836a7fe6
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/nebentraeger.py
> ein Nebenträger, der stirnseitig an einem Hauptträger hängt.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/nebentraeger.py)

## VERANTWORTUNG

Was schräge Schrauben ([[opencivil.verbindungen.arten.vollgewinde|.vollgewinde]]) und ein Balkenschuh
([[opencivil.verbindungen.arten.balkenschuh|.balkenschuh]]) gleich haben: die Masse der beiden Hölzer und wie hoch
sie zueinander liegen.


## EINHEITEN

SI-Basis.

## Inhalt

### nebentraegerfelder

```python
def nebentraegerfelder(verstaerkung: Verstaerkung) -> List[Feld]
```

### haupttraegerfelder

```python
def haupttraegerfelder() -> List[Feld]
```

### ZweiTraeger

```python
class ZweiTraeger
```

Die Höhen dazu – vor oder in einer Form mit den Massen in m.

- `h: float`
- `h_2: float`
- `o: float`

#### ZweiTraeger.raender

```python
def raender(self, erstes: bool) -> Tuple[float, float]
```

Von der halben Höhe des Nebenträgers zu seiner Ober- und Unterkante oder zu der des Hauptträgers.


## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.core.vorgaben]]
- [[opencivil.verbindungen.arten.druck]]
- [[opencivil.verbindungen.arten.holzende]]

## Gebraucht von

- [[opencivil.verbindungen.arten.balkenschuh]]
- [[opencivil.verbindungen.arten.vollgewinde]]
