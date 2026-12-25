---
erzeugt: 2f147f4706c3
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/feuchte.py
> eine Verbindung im Holz, die η_w und f_c,90,d braucht.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/feuchte.py)

## VERANTWORTUNG

Den Beiwert der Holzfeuchte anmelden und zu den Kennwerten der Hölzer ihre
Festigkeit quer zur Faser: was Fugen ([[opencivil.verbindungen.arten.druck|.druck]]) und schräge Schrauben
([[opencivil.verbindungen.arten.vollgewinde|.vollgewinde]]) gleich brauchen.

## Inhalt

### ImHolz

```python
class ImHolz(Verbindung)
```

Siehe Dateikopf.

- `STOSSARTIG = True`
- `feuchteklasse: Feuchteklasse`

#### ImHolz.beiwerte_anmelden

```python
def beiwerte_anmelden(self) -> None
```

#### ImHolz.bezuege

```python
def bezuege(self) -> List[Eingabebezug]
```

Dazu die Festigkeit der Hölzer quer zur Faser: nur hier zählt sie.


## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.core.vorgaben]]
- [[opencivil.material.basis]]
- [[opencivil.material.holz]]
- [[opencivil.verbindungen.bauteil]]

## Gebraucht von

- [[opencivil.verbindungen.arten.balkenschuh]]
- [[opencivil.verbindungen.arten.druck]]
- [[opencivil.verbindungen.arten.vollgewinde]]
- [[opencivil.verbindungen.arten.winkelverbinder]]
