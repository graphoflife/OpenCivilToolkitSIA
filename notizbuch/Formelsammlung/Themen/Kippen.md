---
erzeugt: 9a1cefc14cef
art: thema
tags: [thema]
---
> [!abstract] Grundbruch
> 7 Formeln, in der Folge, in der gerechnet wird.

## Was die Rechnung dazu sagt

Kippen ist ein Grenzzustand Typ 1: die Last muss so nahe bei der Mitte der Sohle stehen, dass die Fuge höchstens bis zur Achse des Fundaments klafft. Ihre Ausmitte ist darum höchstens die Grenzausmitte, die doppelte Kernweite.

## Formeln

1. [[Ausmitte an der Sohle]]
2. [[Breite der Sohle einer Winkelstützmauer]]
3. [[Grenzausmitte des Kippens am Streifen]]
4. [[Erfüllungsgrad]]
5. [[Breite der Sohle einer Schwergewichtsmauer]]
6. [[Bezogene Ausmitte am Rechteck]]
7. [[Grenze nach (39)]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein Fundament kippt, wenn die Resultierende zu weit aus der Mitte rückt:
die Fuge klafft, und der gedrückte Teil der Sohle wird immer kleiner.
SIA 267:2013, 8.5.3.6, begrenzt darum die Ausmitte – am Streifen mit (38)
auf $b/3$ ([[Grenzausmitte des Kippens am Streifen]]), am Rechteck mit
(39) ([[Bezogene Ausmitte am Rechteck]]); die Fuge klafft dann höchstens
bis zur Achse.

Das Kippen ist ein Grenzzustand Typ 1: die Kombination dafür gehört nach
Typ 1 gebildet, mit dem günstigen Eigengewicht klein (SIA 260:2013,
Tabelle 1). Das Werkzeug prüft mit den Kombinationen des Grundbruchs und
sagt das in der Herleitung als Annahme. Ohne Moment steht die Last
mittig, und es gibt nichts nachzuweisen. Dieselbe Regel prüft das
Fundament aus Stahlbeton (`geotechnik/ausmitte.py`).
