---
erzeugt: c536a52703c2
art: modul
tags: [modul]
---
> [!abstract] opencivil/boeschung/__init__.py
> die Stabilität einer Böschung, im Schnitt.
> Paket [[opencivil]] · [Quelltext](../../opencivil/boeschung/__init__.py)

## VERANTWORTUNG

Eine Böschung, gezeichnet aus Schichten und Grundwasser, und was an ihr
gerechnet wird – nach SIA 267:2013 und dem Buch von Lang, Huder, Amann und
Puzrin, «Bodenmechanik und Grundbau», 8. Aufl. 2007, Kap. 9.1. Gebaut wird
in Schritten (Plan vom 2026-11-27, Schritt 15); bis jetzt:

```
modell.py      die Böschung: Schichten als Linien ihrer Oberkante, je mit
               ihrem Boden, das Grundwasser, das Gelände, die Gleitkreise
pruefen.py     was an der Zeichnung nicht stimmt oder fehlt
lamellen.py    der Gleitkörper eines Kreises, in Lamellen geschnitten
verfahren.py   seine Sicherheit F nach Bishop oder Fellenius
nachweis.py    der Geländebruch je Gleitkreis, Grenzzustand Typ 3
werk.py        die Böschung im Rechenwerk, mit ihrem Befund
herleitung.py  wie sie ihre Rechnung aufschreibt
```

Das Raster der Mittelpunkte und die Suche, Polygone nach Janbu, Wand und
Anker, die rasche Absenkung, das Erdbeben und die unendlich lange Böschung
kommen in den nächsten Schritten.

## Module

- [[opencivil.boeschung.erdbeben]] – eine Böschung im Erdbeben: die Ersatzkraft nach SIA 267.
- [[opencivil.boeschung.halt]] – was Wände und Anker einem Gleitkörper entgegenhalten.
- [[opencivil.boeschung.herleitung]] – wie eine Böschung ihre Rechnung aufschreibt.
- [[opencivil.boeschung.isolinien]] – Linien gleichen Werts über einem Raster.
- [[opencivil.boeschung.lamellen]] – ein Gleitkörper, in Lamellen geteilt.
- [[opencivil.boeschung.modell]] – eine Böschung im Schnitt: ihre Schichten und ihr Grundwasser.
- [[opencivil.boeschung.nachweis]] – der Nachweis des Geländebruchs, je Gleitkreis, Gleitpolygon und Suchraster.
- [[opencivil.boeschung.polygonsuche]] – vom gefundenen Kreis zu einem ungünstigeren Gleitpolygon.
- [[opencivil.boeschung.pruefen]] – was einer Böschung fehlt oder an ihrer Zeichnung nicht stimmt.
- [[opencivil.boeschung.rechner]] – womit jeder Gleitkörper einer Böschung gerechnet wird.
- [[opencivil.boeschung.suche]] – der ungünstigste Gleitkreis eines Suchrasters.
- [[opencivil.boeschung.unendlich]] – die unendlich lange Böschung.
- [[opencivil.boeschung.verfahren]] – wie sicher ein Gleitkörper ist: nach Fellenius, Bishop oder Janbu.
- [[opencivil.boeschung.werk]] – eine Böschung im Rechenwerk.
