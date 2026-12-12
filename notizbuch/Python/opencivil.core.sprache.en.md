---
erzeugt: 83394bf3ca09
art: modul
tags: [modul]
---
> [!abstract] opencivil/core/sprache/en/__init__.py
> die Sätze auf Englisch.
> Paket [[opencivil.core.sprache]] · [Quelltext](../../opencivil/core/sprache/en/__init__.py)

## VERANTWORTUNG

Zu jeder deutschen Vorlage die übersetzte, mit denselben Platzhaltern
([[opencivil.core.sprache.text#T|opencivil.core.sprache.text.T]]), und zu jedem Begriff des Lexikons
sein Wort ([[opencivil.core.sprache.en.woerter]]). Was hier fehlt, kommt
deutsch an.

Die Sätze stehen je Gebiet des Codes in einem Teil unter `saetze/`
([[opencivil.core.sprache.teile]]); hier liegen sie zusammen, dazu die
Regeln der Sprache und was noch zu prüfen ist. Bis 2026-12-12 stand alles
in einer Datei, `en.py`.

## Module

- [[opencivil.core.sprache.en.saetze]] – die Sätze auf Englisch, je Gebiet ein Teil.
- [[opencivil.core.sprache.en.woerter]] – die Fachbegriffe auf Englisch.

## Konstanten

- `EINZAHL = 'eins'` – Einzahl nur bei 1 ([[opencivil.core.sprache.text#Konstanten|opencivil.core.sprache.text.EINZAHL]]).
- `EINBUCHSTABIG = frozenset({'a', 'I'})` – Die Wörter aus einem Buchstaben: am Satzanfang gross, kein Formelzeichen ([[opencivil.core.sprache.text#satzanfang|opencivil.core.sprache.text.satzanfang]]).
- `SAETZE = saetze_aus(__name__)` – Je deutsche Vorlage ihre Übersetzung, aus allen Teilen.
- `ZU_PRUEFEN = frozenset()` – Die deutschen Sätze, deren Übersetzung nochmals zu lesen ist: ihr deutscher Satz hat sich geändert, und die Übersetzung zog mit (`werkzeug/sprache_nachziehen.py`). Sie gilt weiter; fertig ist die Sprache erst, wenn hier nichts mehr steht.

## Braucht

- [[opencivil.core.sprache.en.woerter]]
- [[opencivil.core.sprache.teile]]
