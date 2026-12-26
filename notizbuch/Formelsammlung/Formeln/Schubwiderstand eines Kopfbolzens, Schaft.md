---
erzeugt: 6092da946bf4
art: formel
tags: [formel]
normstelle: "SIA 264:2014, 6.1.2.1, (30) und (31)"
---
> [!info] Normstelle
> SIA 264:2014, 6.1.2.1, (30) und (31)

*In der Herleitung: «Was der Schaft auf Schub trägt»*

$$
V_{Rd,s} = \frac{0.8 \cdot f_{u} \cdot A_s}{1.25}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_{u}$ | – | N/mm² | Zwischenwert |
| $A_s$ | – | mm² | [[Querschnitt eines Kopfbolzens]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
V_{Rd,s} = \frac{0.8 \cdot f_{u} \cdot A_s}{1.25} = \frac{0.8 \cdot 450\,\mathrm{N}/\mathrm{mm}^{2} \cdot 380\,\mathrm{mm}^{2}}{1.25} = 109.5\,\mathrm{kN}
$$

## Gebraucht von

- [[Zug und Schub im Schaft eines Kopfbolzens]]

## Im Code

- [[opencivil.verbindungen.mittel.kopfbolzen#stahl_schreiben|stahl_schreiben]]

## Themen

- [[Stahl der Kopfbolzen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ist der Beton stark genug, schert der Schaft ab. Die Zugfestigkeit zählt
höchstens mit 500 N/mm².
