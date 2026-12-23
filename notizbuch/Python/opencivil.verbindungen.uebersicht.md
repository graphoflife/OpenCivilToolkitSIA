---
erzeugt: e118c61eeddf
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/uebersicht.py
> was über der Nachweistabelle einer Verbindung steht.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/uebersicht.py)

## VERANTWORTUNG

Ihre Masse aus den Werten der Lösung ([[opencivil.verbindungen.uebersicht#angaben|angaben]]) und je Kombination,
was wo wirkt ([[opencivil.verbindungen.uebersicht#krafttabelle|krafttabelle]]). Gerechnet
wird hier nichts: die Zahlen stehen im Befund.

## Inhalt

### angaben

```python
def angaben(verbindung: Verbindung, werte: Dict[str, Wert]) -> GleichungBlock
```

Die Masse, wie sie gerechnet wurden – was fehlt, fehlt.

### krafttabelle

```python
def krafttabelle(verbindung: Verbindung, befund: Verbindungsbefund, ohne: AbstractSet[str]=frozenset()) -> TabellenBlock
```

Je Kombination eine Zeile mit den Kräften, die ihre Art zeigt – die `ohne` genannten nicht.


## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.verbindungen.bauteil]]

## Gebraucht von

- [[opencivil.bericht.zusammenfassung]]
