---
erzeugt: 2d093b9bcec9
art: modul
tags: [modul]
---
> [!abstract] opencivil/einwirkungen/hilfe.py
> was hinter dem Fragezeichen der Kacheln steht.
> Paket [[opencivil.einwirkungen]] · [Quelltext](../../opencivil/einwirkungen/hilfe.py)

## VERANTWORTUNG

Die Hilfe je Kapitel der Maske – Ort, Gebäude, Dach, Höhensprung, Wind –, je mit
ihren Zeilen und, wo es eine gibt, der Formel, wie beim Erddruck
([[opencivil.erddruck.hilfe]]). Die Seite zeigt sie nur. Jede Zahl darin
ist die Konstante, mit der der Kern rechnet.

## Konstanten

- `HILFE = {'ort': {'zeilen': [['H_M', T('Höhe des Standorts über Meer; über {gr…` – Was ein Kapitel zeigt: `zeilen` je Zeichen und Satz, dazu `formel`.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.einwirkungen.schnee]]
- [[opencivil.einwirkungen.wind]]

## Gebraucht von

- [[opencivil.web.schneewinddaten]]
