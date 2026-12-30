---
erzeugt: 614d3b62384c
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/legende.py
> was die Sätze unter dem Bild einer Verbindung teilen.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/legende.py)

## VERANTWORTUNG

Jede Art sagt selbst, was unter ihrem Bild steht
([[opencivil.verbindungen.bauteil#Verbindung.legende|legende]]). Hier steht, was
mehrere dazu brauchen: in welcher Kombination am meisten wirkt
([[opencivil.verbindungen.legende#massgebende|massgebende]]), und was dort die Schraube oder der Stift mit der
grössten Kraft bekommt ([[opencivil.verbindungen.legende#am_meisten|am_meisten]]).

## Inhalt

### massgebende

```python
def massgebende(verbindung: 'Verbindung', b: 'Verbindungsbefund', mass: Callable[[Any], float]) -> Optional[Tuple[str, Any]]
```

Der Name der Kombination, deren Wirkung das grösste `mass` hat, und diese
Wirkung – `None`, wo keine gerechnet ist.

### am_meisten

```python
def am_meisten(verbindung: 'Verbindung', b: 'Verbindungsbefund', wirkt: Callable[[Any], Schnittkraefte]) -> Dict[str, Any]
```

In welcher Kombination eine Schraube oder ein Stift am meisten bekommt, und wie viel – leer ohne eine.


## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.gruppe]]

## Gebraucht von

- [[opencivil.verbindungen.arten.einspannung]]
- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.arten.freierknoten]]
- [[opencivil.verbindungen.arten.gekreuzt]]
- [[opencivil.verbindungen.arten.holz_an_blech]]
- [[opencivil.verbindungen.arten.knotenblech]]
- [[opencivil.verbindungen.arten.laschenstoss]]
- [[opencivil.verbindungen.arten.lochblech]]
- [[opencivil.verbindungen.arten.nagelstoss]]
- [[opencivil.verbindungen.arten.profilstoss]]
- [[opencivil.verbindungen.arten.rahmenknoten]]
- [[opencivil.verbindungen.arten.stirnplatte]]
- [[opencivil.verbindungen.arten.stuetzenstoss]]
- [[opencivil.verbindungen.arten.vollgewinde]]
- [[opencivil.verbindungen.arten.winkelanschluss]]
