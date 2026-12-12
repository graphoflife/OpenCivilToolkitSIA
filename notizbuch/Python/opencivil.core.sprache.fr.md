---
erzeugt: e4c66dbaa207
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
- `WOERTER = {'Beton': Wort('béton', 'bétons', 'm'), 'Betonstahl': Wort('acier d’a…` – Die Begriffe des Lexikons, je nach ihrer deutschen Einzahl.
- `SAETZE = {'und': 'et', 'oder': 'ou', '{art:m=Neuer|f=Neue|n=Neues} {art}': "{a…`

## Braucht

- [[opencivil.core.sprache.formen]]
