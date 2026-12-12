---
erzeugt: 6288375a1eba
art: modul
tags: [modul]
---
> [!abstract] opencivil/core/sprache/fr/__init__.py
> die Sätze auf Französisch.
> Paket [[opencivil.core.sprache]] · [Quelltext](../../opencivil/core/sprache/fr/__init__.py)

## VERANTWORTUNG

Zu jeder deutschen Vorlage die übersetzte, mit denselben Platzhaltern
([[opencivil.core.sprache.text#T|opencivil.core.sprache.text.T]]), und zu jedem Begriff des Lexikons
sein Wort ([[opencivil.core.sprache.fr.woerter]]). Was hier fehlt, kommt
deutsch an.

Die Sätze stehen je Gebiet des Codes in einem Teil unter `saetze/`
([[opencivil.core.sprache.teile]]); hier liegen sie zusammen, dazu die
Regeln der Sprache und was noch zu prüfen ist. Bis 2026-12-12 stand alles
in einer Datei, `fr.py`.

## Module

- [[opencivil.core.sprache.fr.saetze]] – die Sätze auf Französisch, je Gebiet ein Teil.
- [[opencivil.core.sprache.fr.woerter]] – die Fachbegriffe auf Französisch.

## Konstanten

- `EINZAHL = 'unter_zwei'` – Einzahl auch bei 0 und 1.5 ([[opencivil.core.sprache.text#Konstanten|opencivil.core.sprache.text.EINZAHL]]).
- `EINBUCHSTABIG = frozenset({'à', 'a', 'y'})` – Die Wörter aus einem Buchstaben: am Satzanfang gross, kein Formelzeichen ([[opencivil.core.sprache.text#satzanfang|opencivil.core.sprache.text.satzanfang]]).
- `SAETZE = saetze_aus(__name__)` – Je deutsche Vorlage ihre Übersetzung, aus allen Teilen.
- `ZU_PRUEFEN = frozenset()` – Die deutschen Sätze, deren Übersetzung nochmals zu lesen ist: ihr deutscher Satz hat sich geändert, und die Übersetzung zog mit (`werkzeug/sprache_nachziehen.py`). Sie gilt weiter; fertig ist die Sprache erst, wenn hier nichts mehr steht.

## Braucht

- [[opencivil.core.sprache.fr.woerter]]
- [[opencivil.core.sprache.teile]]
