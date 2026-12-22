---
erzeugt: 862623712c86
art: modul
tags: [modul]
---
> [!abstract] opencivil/stuetzmauer/uebersicht.py
> was über der Nachweistabelle einer Stützmauer steht.
> Paket [[opencivil.stuetzmauer]] · [Quelltext](../../opencivil/stuetzmauer/uebersicht.py)

## VERANTWORTUNG

Die Masse der Mauer, aus den Werten der Lösung ([[opencivil.stuetzmauer.uebersicht#angaben|angaben]]), und je
Sohlfall die Kräfte an der Sohle mit Ausmitte und Pressung
([[opencivil.stuetzmauer.uebersicht#sohltabelle|sohltabelle]]). Gerechnet wird hier nichts: die Zahlen stehen im
Befund.

## Inhalt

### angaben

```python
def angaben(mauer: Stuetzmauer, werte: Dict[str, Wert]) -> GleichungBlock
```

Höhe, Fussplatte und Tiefe der Sohle, wie sie gerechnet wurden – was fehlt, fehlt.

### sohltabelle

```python
def sohltabelle(befund: Befund) -> Optional[TabellenBlock]
```

Je Sohlfall eine Zeile, je Meter: N, T und M an der Sohle, die Ausmitte
nach vorn und die Pressung an der Vorder- und Hinterkante – «–», wo die
Resultierende die Sohle verlässt.


## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.stuetzmauer.bauteil]]
- [[opencivil.stuetzmauer.kraefte]]

## Gebraucht von

- [[opencivil.bericht.zusammenfassung]]
