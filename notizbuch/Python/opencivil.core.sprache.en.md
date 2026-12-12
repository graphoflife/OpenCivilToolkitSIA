---
erzeugt: cd8c3094865e
art: modul
tags: [modul]
---
> [!abstract] opencivil/core/sprache/en.py
> die Sätze auf Englisch.
> Paket [[opencivil.core.sprache]] · [Quelltext](../../opencivil/core/sprache/en.py)

## VERANTWORTUNG

Zu jeder deutschen Vorlage die übersetzte, mit denselben Platzhaltern
([[opencivil.core.sprache.text#T|opencivil.core.sprache.text.T]]), und zu jedem Begriff des Lexikons
sein Wort ([[opencivil.core.sprache.lexikon]]). Was hier fehlt, kommt
deutsch an. Ein Wort ohne Quelle ist noch nicht nachgeschlagen.

## Konstanten

- `EINZAHL = 'eins'` – Einzahl nur bei 1 ([[opencivil.core.sprache.text#Konstanten|opencivil.core.sprache.text.EINZAHL]]).
- `EINBUCHSTABIG = frozenset({'a', 'I'})` – Die Wörter aus einem Buchstaben: am Satzanfang gross, kein Formelzeichen ([[opencivil.core.sprache.text#satzanfang|opencivil.core.sprache.text.satzanfang]]).
- `WOERTER = {'Beton': Wort('concrete', 'concretes', '', quelle='Wikidata (wbgeten…` – Die Begriffe des Lexikons, je nach ihrer deutschen Einzahl.
- `SAETZE = {'und': 'and', 'oder': 'or', '{art:m=Neuer|f=Neue|n=Neues} {art}': 'N…`
- `ZU_PRUEFEN = frozenset()` – Die deutschen Sätze, deren Übersetzung nochmals zu lesen ist: ihr deutscher Satz hat sich geändert, und die Übersetzung zog mit (`werkzeug/sprache_nachziehen.py`). Sie gilt weiter; fertig ist die Sprache erst, wenn hier nichts mehr steht.

## Braucht

- [[opencivil.core.sprache.formen]]
