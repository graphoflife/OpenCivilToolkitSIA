---
erzeugt: 719cc346f0a8
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.3.4.3.2"
---
> [!info] Normstelle
> SIA 262:2025, 4.3.4.3.2

*In der Herleitung: «Was der Verguss im oberen Drittel trägt»*

$$
H_{Rd} = b \cdot \frac{t}{3} \cdot f_{Rd}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b$ | Breite der Stütze, quer zur Querkraft | mm | Vorgabe |
| $t$ | Wie tief die Stütze im Köcher steckt | mm | Vorgabe |
| $f_{Rd}$ | – | N/mm² | [[Druckfestigkeit eines Vergusses]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
H_{Rd} = b \cdot \frac{t}{3} \cdot f_{Rd} = 400\,\mathrm{mm} \cdot \frac{950\,\mathrm{mm}}{3} \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} = 1520\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_koecher#Wanddruck.im_koecher|Wanddruck.im_koecher]]

## Themen

- [[Druck der Stütze gegen den Köcher]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Oben liegt die Stütze auf einem Drittel der Tiefe und auf ihrer ganzen Breite
an. Diese Fläche, mal was im Verguss drücken darf.
