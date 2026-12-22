---
erzeugt: 1206cb4a923a
art: modul
tags: [modul]
---
> [!abstract] opencivil/stuetzmauer/hilfe.py
> was hinter dem Fragezeichen einer Stützmauer steht.
> Paket [[opencivil.stuetzmauer]] · [Quelltext](../../opencivil/stuetzmauer/hilfe.py)

## VERANTWORTUNG

Die Hilfe je Kapitel der Maske einer Stützmauer, je mit ihren Zeilen. Die
Seite zeigt sie nur (web/js/stuetzmauer.js, `katalog.stuetzmauer.hilfe`),
wie beim Erddruck ([[opencivil.erddruck.hilfe]]). Jede Zahl darin ist
die Konstante, mit der der Kern rechnet.

## Konstanten

- `_BEIWERTE = Beiwerte()`
- `_ERDDRUCK = [[T('Standsicherheit'), T('in der Regel aktiv: die Mauer darf sich et…` – Was unter «Erddruck» für beide Bauarten gilt.
- `HILFE = {'form': {'zeilen': [['H', T('von der Sohle bis zur Oberkante der Wan…` – Was ein Kapitel zeigt: `zeilen` je Zeichen und Satz.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.geotechnik.erddruck]]
- [[opencivil.stuetzmauer.bauteil]]
- [[opencivil.stuetzmauer.fugen]]
- [[opencivil.stuetzmauer.herleitung]]
- [[opencivil.stuetzmauer.kraefte]]

## Gebraucht von

- [[opencivil.web.stuetzmauerdaten]]
