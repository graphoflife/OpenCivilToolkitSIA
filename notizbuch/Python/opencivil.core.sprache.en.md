---
erzeugt: 851c88608c42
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
- `WOERTER = {'Beton': Wort('concrete', 'concretes', ''), 'Betonstahl': Wort('rein…` – Die Begriffe des Lexikons, je nach ihrer deutschen Einzahl.
- `SAETZE = {'und': 'and', 'oder': 'or', '{art:m=Neuer|f=Neue|n=Neues} {art}': 'N…`

## Braucht

- [[opencivil.core.sprache.formen]]
