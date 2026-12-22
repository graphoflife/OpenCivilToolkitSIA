---
erzeugt: 04e2c7aae6af
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Zugkraft der fliessenden Bewehrung»*

$$
F_s = a_{s,W,h} \cdot f_{yd}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $a_{s,W,h}$ | – | mm²/m | [[Bewehrung je Meter]] |
| $f_{yd}$ | Bemessungswert der Fliessgrenze | N/mm² | [[Bemessungswert der Fliessgrenze]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
F_s = a_{s,W,h} \cdot f_{yd} = 1696\,\mathrm{mm}^{2}/\mathrm{m} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 737.6\,\mathrm{kN}/\mathrm{m}
$$

## Gebraucht von

- [[Biegewiderstand]]
- [[Gedrückte Fläche]]
- [[Tiefe des Spannungsblocks]]

## Im Code

- [[opencivil.fundament.gemeinsam#biegewiderstand_schreiben|biegewiderstand_schreiben]]

## Themen

- [[Biegung]]
- [[Sprödes Versagen]]
- [[Obere Bewehrung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Im Bruchzustand der Biegung fliesst die Bewehrung: jeder Stab zieht mit der
Fliessgrenze $f_{yd}$. Alle Stäbe im Schnitt zusammen geben
$F_s = A_s \cdot f_{yd}$, am Einzelfundament über die ganze Breite der
Sohle ([[Bewehrung über die Breite]]), am Streifen je Meter. Ob der
Querschnitt dabei verformungsfähig bleibt, prüft der Nachweis der
Druckzonenhöhe.

Im Beispiel: $2949\,\mathrm{mm^2} \cdot 435\,\mathrm{N/mm^2} = 1282.1$ kN;
die 435 sind gerundet, genau ist $f_{yd} = 500/1.15 = 434.8$ N/mm². $F_s$
bestimmt die [[Tiefe des Spannungsblocks]], und mit dem inneren Hebelarm
gibt sie den [[Biegewiderstand]], $M_{Rd} = F_s \cdot z$.
