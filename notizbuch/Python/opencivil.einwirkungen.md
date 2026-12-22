---
erzeugt: 31d9aea6626b
art: modul
tags: [modul]
---
> [!abstract] opencivil/einwirkungen/__init__.py
> Lasten, die der Ort und die Form eines Gebäudes geben, nach SIA 261:2020.
> Paket [[opencivil]] · [Quelltext](../../opencivil/einwirkungen/__init__.py)

```
schnee.py       die Schneelast auf dem Gelände und auf dem Dach (Kap. 5)
wind.py         die Windlast: Staudruck, Drücke, Kräfte (Kap. 6)
windbeiwerte.py die Tabellen 31 bis 41 des Anhangs C
werk.py         ein Gebäude mit seinen Lasten im Rechenwerk
herleitung.py   wie es den Schnee aufschreibt
windherleitung.py  und den Wind
lastwahl.py     welche Last ein Stab oder eine Decke davon nimmt
hilfe.py        was hinter dem Fragezeichen der Kacheln steht
```

Einen Nachweis führt hier nichts: Schnee und Wind sind Einwirkungen für andere
Bauteile, wie der Erddruck.

## Module

- [[opencivil.einwirkungen.herleitung]] – wie ein Gebäude seine Schneelast aufschreibt.
- [[opencivil.einwirkungen.hilfe]] – was hinter dem Fragezeichen der Kacheln steht.
- [[opencivil.einwirkungen.lastwahl]] – eine Last aus Schnee und Wind, wie ein Bauteil sie wählt.
- [[opencivil.einwirkungen.schnee]] – die Schneelast nach SIA 261:2020, Kap. 5.
- [[opencivil.einwirkungen.werk]] – ein Gebäude mit seinen Lasten im Rechenwerk.
- [[opencivil.einwirkungen.wind]] – die Windlast nach SIA 261:2020, Kap. 6.
- [[opencivil.einwirkungen.windbeiwerte]] – die Druck- und Kraftbeiwerte des Winds, SIA 261:2020, Anhang C.
- [[opencivil.einwirkungen.windherleitung]] – wie ein Gebäude seine Windlast aufschreibt.
