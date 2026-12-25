---
erzeugt: 60b2af84a703
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 4.6.5.1; 4.5.1.3, (7)"
---
> [!info] Normstelle
> SIA 263:2013, 4.6.5.1; 4.5.1.3, (7)

*In der Herleitung: «Die Rippen mit dem Streifen, bis sie knicken»*

$$
F_{D,o,Rd} = \frac{\chi_{K,o} \cdot A_{R,o} \cdot f_{y}}{\gamma_{M1}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\chi_{K,o}$ | – | – | Zwischenwert |
| $A_{R,o}$ | – | mm² | [[Fläche eines Rippenpaars mit Steg]] |
| $f_{y}$ | Streckgrenze | N/mm² | Vorgabe |
| $\gamma_{M1}$ | Widerstandsbeiwert für Festigkeits- und Stabilitätsnachweise | – | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
F_{D,o,Rd} = \frac{\chi_{K,o} \cdot A_{R,o} \cdot f_{y,\text{S355}}}{\gamma_{M1,\text{S355}}} = \frac{1 \cdot 2307\,\mathrm{mm}^{2} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} = 780\,\mathrm{kN}
$$

## Gebraucht von

- [[Flanschkraft auf Druck]]

## Im Code

- [[opencivil.verbindungen.arten.rahmenknoten#Rahmenknoten._druck_schreiben|Rahmenknoten._druck_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Kraft geht von einer Seite in die Rippen und gibt sich über ihre Länge an
den Steg ab. Die Norm fasst das in einer kürzeren Knicklänge zusammen, siehe
[[Knicklänge einer Rippe]]. Die Kurve c gilt für einen vollen Querschnitt; für
das Kreuz aus Rippen und Steg ist das eine Annahme.
