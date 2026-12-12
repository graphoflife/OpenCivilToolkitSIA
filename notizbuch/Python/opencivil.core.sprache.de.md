---
erzeugt: 11bc674c5571
art: modul
tags: [modul]
---
> [!abstract] opencivil/core/sprache/de.py
> Deutsch, die Sprache, in der jeder Satz
> Paket [[opencivil.core.sprache]] · [Quelltext](../../opencivil/core/sprache/de.py)

entsteht.


## VERANTWORTUNG

Jede Vorlage ist deutsch ([[opencivil.core.sprache.text#T|opencivil.core.sprache.text.T]]), darum
stehen hier keine Sätze: nur die Regel der Einzahl und die deutschen Wörter
des Lexikons ([[opencivil.core.sprache.lexikon]]), mit ihrem Geschlecht.
Massgebend ist die deutsche Fassung.

Bis 2026-12-12 trug jede Materialart ihr Geschlecht selbst
([[opencivil.material.arten#Materialart|opencivil.material.arten.Materialart]]).

## Konstanten

- `EINZAHL = 'eins'` – Einzahl nur bei 1 ([[opencivil.core.sprache.text#Konstanten|opencivil.core.sprache.text.EINZAHL]]).
- `EINBUCHSTABIG = frozenset()` – Kein deutsches Wort hat nur einen Buchstaben: einer allein ist ein Formelzeichen ([[opencivil.core.sprache.text#satzanfang|opencivil.core.sprache.text.satzanfang]]).
- `WOERTER = {'Beton': Wort('Beton', 'Betone', 'm'), 'Betonstahl': Wort('Betonstah…` – Die Begriffe des Lexikons; ein Begriff heisst nach seiner Einzahl hier.

## Braucht

- [[opencivil.core.sprache.formen]]
