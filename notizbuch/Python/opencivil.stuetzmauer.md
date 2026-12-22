---
erzeugt: 8ac52130c3a9
art: modul
tags: [modul]
---
> [!abstract] opencivil/stuetzmauer/__init__.py
> eine Stützmauer im Schnitt, je Meter.
> Paket [[opencivil]] · [Quelltext](../../opencivil/stuetzmauer/__init__.py)

## VERANTWORTUNG

Der Rechenkern der App «Stützmauer»: eine Winkelstützmauer aus Stahlbeton
mit dem Boden dahinter, ihre Gewichte, der Erddruck und die Kräfte an der
Sohle – nach SIA 267:2013, Kap. 12, SIA 260:2013, Tabelle 1, und dem Buch
von Lang, Huder, Amann und Puzrin, «Bodenmechanik und Grundbau», 8. Aufl.
2007, Kap. 9.3.

```
geometrie.py   die Form und ihre Körper: Beton und Boden, je mit
               Gewicht und Lage
kraefte.py     Erddruck, Wasser und Lasten am Kopf, und was davon je
               Sohlfall an der Sohle wirkt
bauteil.py     die Mauer im Rechenwerk mit ihren Vorgaben
herleitung.py  was die Rechnung aufschreibt
baugrund.py    die Nachweise an der Sohle: Kippen und Kern
hilfe.py       was hinter dem Fragezeichen der Maske steht
```

Den Erddruck rechnet [[opencivil.erddruck.wand]]; Grundbruch, Gleiten
und Setzung rechnen ihre Apps, an die die Mauer sie gibt
([[opencivil.projekt.aufbau.stuetzmauer]]).

## Module

- [[opencivil.stuetzmauer.baugrund]] – die Nachweise einer Stützmauer an der Sohle: Kippen und Kern.
- [[opencivil.stuetzmauer.bauteil]] – eine Stützmauer im Rechenwerk.
- [[opencivil.stuetzmauer.beton]] – die Nachweise in Wand und Fussplatte einer Winkelstützmauer.
- [[opencivil.stuetzmauer.fugen]] – die Fugen in einer Schwergewichtsmauer.
- [[opencivil.stuetzmauer.geometrie]] – die Form einer Stützmauer und ihre Körper.
- [[opencivil.stuetzmauer.herleitung]] – wie eine Stützmauer ihre Rechnung aufschreibt.
- [[opencivil.stuetzmauer.hilfe]] – was hinter dem Fragezeichen einer Stützmauer steht.
- [[opencivil.stuetzmauer.kraefte]] – was auf eine Stützmauer wirkt und was davon an der Sohle ankommt.
- [[opencivil.stuetzmauer.schnitte]] – die Schnitte in Wand und Fussplatte einer Winkelstützmauer.
- [[opencivil.stuetzmauer.uebersicht]] – was über der Nachweistabelle einer Stützmauer steht.
- [[opencivil.stuetzmauer.unbewehrt]] – die Nachweise im Beton einer Schwergewichtsmauer.
