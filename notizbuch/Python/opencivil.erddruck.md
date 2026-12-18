---
erzeugt: 27b1d652208f
art: modul
tags: [modul]
---
> [!abstract] opencivil/erddruck/__init__.py
> der Erddruck auf eine Wand, im Schnitt.
> Paket [[opencivil]] · [Quelltext](../../opencivil/erddruck/__init__.py)

## VERANTWORTUNG

Eine Wand mit dem Boden dahinter in Schichten, und was auf sie drückt:
aktiver Erddruck, erhöht aktiver, Ruhedruck oder Erdwiderstand, dazu das
Wasser – nach SIA 261:2020, 4.3, SIA 267:2013, 12.4 und dem Buch von Lang,
Huder, Amann und Puzrin, «Bodenmechanik und Grundbau», 8. Aufl. 2007,
Kap. 9.3, 10.3 und 14.5. Bis jetzt der Kern:

```
wand.py        die Wand und ihre Schichten, gerechnet: Beiwerte,
               Verlauf über die Tiefe, Resultierende, Gleitkeil
herleitung.py  wie sie ihre Rechnung aufschreibt
```

Die Regeln selbst – Beiwerte nach Coulomb, Ruhedruck, Gleitfläche –
stehen in [[opencivil.geotechnik.erddruck]], für jede App. Der Eintrag
im Projekt, das Rechenwerk und die Seite kommen im nächsten Schritt.

## Module

- [[opencivil.erddruck.herleitung]] – wie eine Wand ihren Erddruck aufschreibt.
- [[opencivil.erddruck.hilfe]] – was hinter dem Fragezeichen eines Erddrucks steht.
- [[opencivil.erddruck.wand]] – der Erddruck auf eine Wand, als Zahlen.
- [[opencivil.erddruck.werk]] – eine Wand und ihr Erddruck im Rechenwerk.
