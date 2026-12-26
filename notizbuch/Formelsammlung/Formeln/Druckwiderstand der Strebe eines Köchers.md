---
erzeugt: 7ca32e00d3d8
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.2.1.7"
---
> [!info] Normstelle
> SIA 262:2025, 4.2.1.7

*In der Herleitung: «Was sie in beiden Wänden zusammen trägt»*

$$
D_{Rd} = 2 \cdot d_w \cdot \frac{t}{3} \cdot \cos \alpha \cdot f_{c,S}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $d_w$ | Dicke der Wände des Köchers | mm | Vorgabe |
| $t$ | Wie tief die Stütze im Köcher steckt | mm | Vorgabe |
| $\alpha$ | – | ° | [[Winkel der Strebe in einem Köcher]] |
| $f_{c,S}$ | – | N/mm² | [[Druckfestigkeit einer Strebe]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  D_{Rd} &= 2 \cdot d_w \cdot \frac{t}{3} \cdot \cos \alpha \cdot f_{c,S} \\
  &= 2 \cdot 250\,\mathrm{mm} \cdot \frac{950\,\mathrm{mm}}{3} \cdot \cos 39.5{}^{\circ} \cdot 11\,\mathrm{N}/\mathrm{mm}^{2} \\
  &= 1343.3\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_koecher#Laengswand.im_koecher|Laengswand.im_koecher]]

## Themen

- [[Strebe in den Längswänden]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

In jeder der zwei Längswände steht eine Strebe, so breit wie die Wand. Oben ist
sie so hoch wie der Druck der Stütze, ein Drittel der Tiefe; quer zu ihrer
Richtung gemessen bleibt davon der Anteil mit dem Kosinus ihres Winkels.
