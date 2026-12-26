---
erzeugt: 797dd9480fec
art: formel
tags: [formel]
normstelle: "SN EN 1992-4, 7.2.1.5, aus zweiter Hand"
---
> [!info] Normstelle
> SN EN 1992-4, 7.2.1.5, aus zweiter Hand

*In der Herleitung: «Bis der Kopf durch den Beton zieht»*

$$
N_{Rd,p} = \frac{k_2 \cdot A_h \cdot f_{ck}}{\gamma_c}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $k_2$ | – | – | Zwischenwert |
| $A_h$ | – | mm² | [[Druckfläche unter dem Kopf eines Bolzens]] |
| $f_{ck}$ | Charakteristische Zylinderdruckfestigkeit | N/mm² | Vorgabe |
| $\gamma_c$ | Teilsicherheitsbeiwert für Beton | – | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
N_{Rd,p} = \frac{k_2 \cdot A_h \cdot f_{ck}}{\gamma_c} = \frac{7.5 \cdot 582\,\mathrm{mm}^{2} \cdot 30\,\mathrm{N}/\mathrm{mm}^{2}}{1.5} = 87.3\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.mittel.kopfbolzen#kopf_schreiben|kopf_schreiben]]

## Themen

- [[Beton auf Zug]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Unter dem Kopf steht der Beton auf kleiner Fläche unter hohem Druck, ringsum
festgehalten. Darum trägt er dort ein Mehrfaches seiner Druckfestigkeit: 7.5-mal
in gerissenem, 10.5-mal in ungerissenem Beton. Wird es zu viel, zieht sich der
Kopf durch den Beton.
