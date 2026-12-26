---
erzeugt: b00783572ba7
art: formel
tags: [formel]
normstelle: "SN EN 1992-4, 7.2.1.3, aus zweiter Hand"
---
> [!info] Normstelle
> SN EN 1992-4, 7.2.1.3, aus zweiter Hand

*In der Herleitung: «Was der Schaft auf Zug trägt»*

$$
N_{Rd,s} = \frac{A_s \cdot f_{u,B}}{\gamma_{Ms}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $A_s$ | – | mm² | [[Querschnitt eines Kopfbolzens]] |
| $f_{u,B}$ | Zugfestigkeit der Bolzen | N/mm² | Vorgabe |
| $\gamma_{Ms}$ | – | – | [[Widerstandsbeiwert eines Kopfbolzens auf Zug]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
N_{Rd,s} = \frac{A_s \cdot f_{u,B}}{\gamma_{Ms}} = \frac{380\,\mathrm{mm}^{2} \cdot 450\,\mathrm{N}/\mathrm{mm}^{2}}{1.54} = 110.9\,\mathrm{kN}
$$

## Gebraucht von

- [[Zug und Schub im Schaft eines Kopfbolzens]]

## Im Code

- [[opencivil.verbindungen.mittel.kopfbolzen#stahl_schreiben|stahl_schreiben]]

## Themen

- [[Stahl der Kopfbolzen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Schaft reisst bei seiner Zugfestigkeit, geteilt durch den
Widerstandsbeiwert.
