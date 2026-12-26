---
erzeugt: c611e9bb4e4b
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 5.1.2.1, (38)"
---
> [!info] Normstelle
> SIA 263:2013, 5.1.2.1, (38)

*In der Herleitung: «Druck am Ende des Schlitzes»*

$$
N_{Rd,net} = \frac{A_{net} \cdot f_{y}}{\gamma_{M1}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $A_{net}$ | – | mm² | [[Fläche eines geschlitzten Rohrs]] |
| $f_{y}$ | Streckgrenze | N/mm² | Vorgabe |
| $\gamma_{M1}$ | Widerstandsbeiwert für Festigkeits- und Stabilitätsnachweise | – | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
N_{Rd,net} = \frac{A_{net} \cdot f_{y,\text{S355}}}{\gamma_{M1,\text{S355}}} = \frac{1733\,\mathrm{mm}^{2} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} = 586\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_rohr#RohrAmSchlitz.fall|RohrAmSchlitz.fall]]

## Themen

- [[Rohr am Schlitz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Unter Druck reisst nichts. Am Ende des Schlitzes fehlt dem Rohr aber ein Stück
seiner Fläche; der Rest darf nicht über die Fliessgrenze.
