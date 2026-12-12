---
erzeugt: 3d93438dcfae
art: modul
tags: [modul]
---
> [!abstract] opencivil/core/sprache/fr.py
> die Sätze auf Französisch.
> Paket [[opencivil.core.sprache]] · [Quelltext](../../opencivil/core/sprache/fr.py)

## VERANTWORTUNG

Zu jeder deutschen Vorlage die übersetzte, mit denselben Platzhaltern
([[opencivil.core.sprache.text#T|opencivil.core.sprache.text.T]]), und zu jedem Begriff des Lexikons
sein Wort ([[opencivil.core.sprache.lexikon]]). Was hier fehlt, kommt
deutsch an. Ein Wort ohne Quelle ist noch nicht nachgeschlagen.

## Konstanten

- `EINZAHL = 'unter_zwei'` – Einzahl auch bei 0 und 1.5 ([[opencivil.core.sprache.text#Konstanten|opencivil.core.sprache.text.EINZAHL]]).
- `EINBUCHSTABIG = frozenset({'à', 'a', 'y'})` – Die Wörter aus einem Buchstaben: am Satzanfang gross, kein Formelzeichen ([[opencivil.core.sprache.text#satzanfang|opencivil.core.sprache.text.satzanfang]]).
- `WOERTER = {'Beton': Wort('béton', 'bétons', 'm'), 'Betonstahl': Wort('acier d’a…` – Die Begriffe des Lexikons, je nach ihrer deutschen Einzahl.
- `SAETZE = {'und': 'et', 'oder': 'ou', '{art:m=Neuer|f=Neue|n=Neues} {art}': "{a…`
- `ZU_PRUEFEN = frozenset()` – Die deutschen Sätze, deren Übersetzung nochmals zu lesen ist: ihr deutscher Satz hat sich geändert, und die Übersetzung zog mit (`werkzeug/sprache_nachziehen.py`). Sie gilt weiter; fertig ist die Sprache erst, wenn hier nichts mehr steht.

## Braucht

- [[opencivil.core.sprache.formen]]
