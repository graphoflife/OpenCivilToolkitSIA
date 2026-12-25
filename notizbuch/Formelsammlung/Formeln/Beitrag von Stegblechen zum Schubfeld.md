---
erzeugt: 33723dbb57db
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 6.6.3.3, (89)"
---
> [!info] Normstelle
> SIA 263:2013, 6.6.3.3, (89)

*In der Herleitung: «Was die Stegbleche dazu tragen»*

$$
\Delta V_{st,Rd} = n_S \cdot t_S \cdot b_S \cdot \frac{\tau_{y}}{\gamma_{M1}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $n_S$ | – | – | Zwischenwert |
| $t_S$ | Dicke eines Stegblechs | mm | Vorgabe |
| $b_S$ | Breite eines Stegblechs, quer zur Stütze | mm | Vorgabe |
| $\tau_{y}$ | Fliessschubspannung | N/mm² | Vorgabe |
| $\gamma_{M1}$ | Widerstandsbeiwert für Festigkeits- und Stabilitätsnachweise | – | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\Delta V_{st,Rd} = n_S \cdot t_S \cdot b_S \cdot \frac{\tau_{y,\text{S355}}}{\gamma_{M1,\text{S355}}} = 1 \cdot 8\,\mathrm{mm} \cdot 130\,\mathrm{mm} \cdot \frac{205\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} = 203\,\mathrm{kN}
$$

## Gebraucht von

- [[Schubfeld mit Stegblechen]]

## Im Code

- [[opencivil.verbindungen.arten.rahmenknoten#Rahmenknoten|Rahmenknoten._schubfeld_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein Blech auf dem Steg trägt denselben Schub wie ein dickerer Steg, auf seiner
Breite b_S. Es muss dafür höher sein als der Träger und ringsum angeschweisst,
siehe [[Schub in einem Stegblech]]. Dünner als 1/40 seiner Breite nimmt die App
es nicht an: es könnte beulen.
