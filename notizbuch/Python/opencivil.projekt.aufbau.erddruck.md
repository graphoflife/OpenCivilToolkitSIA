---
erzeugt: 3d014b255a4f
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/aufbau/erddruck.py
> der Erddruck auf eine Wand wird Rechnung.
> Paket [[opencivil.projekt.aufbau]] · [Quelltext](../../opencivil/projekt/aufbau/erddruck.py)

## VERANTWORTUNG

Aus einem [[opencivil.projekt.erddruck#ErddruckEintrag|ErddruckEintrag]] die Wand im
Rechenwerk mit ihren Kennzahlen, den Bemessungswerten je Meter
([[opencivil.projekt.aufbau.erddruck#bauen|bauen]]). Je Schicht ihr Boden, ein Material – fehlt er einer,
steht das am Ort der Schicht –, mit Grundwasser seine Flüssigkeit.

Ob der Boden mit seinem Verhalten trägt, ob er gesättigt schwerer ist als
das Wasser, ob die Schichten bis zum Fuss reichen und ob es nach Coulomb
einen Keil gibt, prüft die Wand selbst
([[opencivil.erddruck.wand#pruefen|pruefen]]), mit den Zahlen des Projekts
schon beim Bauen ([[opencivil.erddruck.werk#Erddruckwand.vorab|vorab]]).
Hält sie eine Meldung an, bleibt die Wand unfertig, grau, wo etwas fehlt,
rot, wo es sich widerspricht – wie die Meldung –, und der Rest rechnet
weiter. Bis 2026-12-18 hielten Grundbruch und Pfahl einen Boden, der nicht
trägt, je mit einer eigenen Regel an
([[opencivil.projekt.aufbau.kern#tragender_boden|tragender_boden]]); hier steht sie
einmal, im Kern der Wand.

## Inhalt

### bauen

```python
def bauen(art: 'Bauteilart', eintrag: ErddruckEintrag, aufbau: Aufbau) -> Bauteil
```

Eine Wand mit dem Boden dahinter und ihre Rechnung, als Kennzahlen
angemeldet ([[opencivil.projekt.aufbau.kern#Aufbau.kennzahlen_eintragen|kennzahlen_eintragen]])
– wenn sie rechnet, sonst hält die erste Meldung sie an, die das tut.
Jede Zahl in der Einheit ihres Feldes
([[opencivil.projekt.felder#als_groesse|als_groesse]]).


## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.erddruck.werk]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.erddruck]]
- [[opencivil.projekt.felder]]
- [[opencivil.projekt.meldung]]

## Gebraucht von

- [[opencivil.projekt.aufbau]]
