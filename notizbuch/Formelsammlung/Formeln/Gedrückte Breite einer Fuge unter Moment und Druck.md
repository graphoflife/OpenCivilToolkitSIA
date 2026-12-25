---
erzeugt: 56991f13b202
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Gedrückte Breite: nur dort haftet die Fuge»*

$$
x = d - \frac{2 \cdot M_{Ed}}{P_{Ed}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $d$ | Dicke der Fuge, in der Richtung von V | mm | Vorgabe |
| $M_{Ed}$ | – | kNm | Zwischenwert |
| $P_{Ed}$ | – | kN | [[Druck aus der Normalkraft]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
x = d - \frac{2 \cdot M_{Ed}}{P_{Ed}} = 300\,\mathrm{mm} - \frac{2 \cdot 20\,\mathrm{kNm}}{400\,\mathrm{kN}} = 200\,\mathrm{mm}
$$

## Gebraucht von

- [[Schubwiderstand einer Fuge mit Stäben]]

## Im Code

- [[opencivil.verbindungen.nachweise_fuge#Fugenschub._breite|Fugenschub._breite]]

## Themen

- [[Schub in der Fuge]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ohne Stäbe muss der Druck allein das Moment halten. Er rückt aus der Mitte, um
$M/P$, und die gedrückte Breite liegt symmetrisch um ihn. Bei $M = P \cdot d/2$
stünde er auf der Kante, und es bliebe keine Breite mehr.
