---
erzeugt: d10e2e73f804
art: modul
tags: [modul]
---
> [!abstract] opencivil/fundament/uebersicht.py
> was über der Nachweistabelle eines Fundaments steht.
> Paket [[opencivil.fundament]] · [Quelltext](../../opencivil/fundament/uebersicht.py)

## VERANTWORTUNG

Die Angaben zum Fundament, aus den Werten der Lösung ([[opencivil.fundament.uebersicht#angaben|angaben]]), und
je Kombination die Kräfte an der Sohle mit der grössten und kleinsten
Pressung ([[opencivil.fundament.uebersicht#sohltabelle|sohltabelle]]). Gerechnet wird hier nichts: die Zahlen
stehen im Befund.

## Inhalt

### angaben

```python
def angaben(fundament: Betonfundament, werte: Dict[str, Wert]) -> GleichungBlock
```

Die Form und ihre Masse, wie sie gerechnet wurden – was fehlt, fehlt.

### sohltabelle

```python
def sohltabelle(fundament: Betonfundament, befund: Fundamentbefund) -> Optional[TabellenBlock]
```

Je Kombination und Beiwert des Gewichts eine Zeile: N und die Momente an
der Sohle, mit dem Gewicht, und die Pressung am Rand – «–», wo die
Resultierende die Sohle verlässt. Beim Streifen je Meter, ohne M_y.


## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.fundament.bauteil]]
- [[opencivil.fundament.pressung]]

## Gebraucht von

- [[opencivil.bericht.zusammenfassung]]
