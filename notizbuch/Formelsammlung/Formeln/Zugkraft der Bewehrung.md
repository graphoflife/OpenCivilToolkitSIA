---
erzeugt: d9eb8ab4dda4
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Zugkraft der fliessenden Bewehrung»*

$$
F_s = A_s \cdot f_{yd}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $A_s$ | – | mm² | [[Bewehrung über die Breite]] |
| $f_{yd}$ | Bemessungswert der Fliessgrenze | N/mm² | [[Bemessungswert der Fliessgrenze]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
F_s = A_s \cdot f_{yd} = 2949\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 1282.1\,\mathrm{kN}
$$

## Gebraucht von

- [[Biegewiderstand]]
- [[Gedrückte Fläche]]
- [[Tiefe des Spannungsblocks]]

## Im Code

- [[opencivil.fundament.gemeinsam#biegewiderstand_schreiben|biegewiderstand_schreiben]]

## Themen

- [[Biegung]]
- [[Obere Bewehrung]]
- [[Sprödes Versagen]]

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
