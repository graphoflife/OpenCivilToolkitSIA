---
erzeugt: 1b394204fabf
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 6.9.2.1, (115)"
---
> [!info] Normstelle
> SIA 265:2012, 6.9.2.1, (115)

*In der Herleitung: «Was die Stirn des Einschnitts trägt»*

$$
R_{S,d} = \frac{\eta_w \cdot f_{c,\alpha,d} \cdot b_K \cdot t_v}{\cos \beta}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\eta_w$ | Beiwert der Holzfeuchte | – | Vorgabe |
| $f_{c,\alpha,d}$ | – | N/mm² | [[Druckfestigkeit eines schiefen Stosses aus Holz]] |
| $b_K$ | – | mm | Zwischenwert |
| $t_v$ | Tiefe des Einschnitts | mm | Vorgabe |
| $\beta$ | Winkel zwischen Strebe und Gurt | ° | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
R_{S,d} = \frac{\eta_w \cdot f_{c,\alpha,d} \cdot b_K \cdot t_v}{\cos \beta} = \frac{1 \cdot 6.64\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 40\,\mathrm{mm}}{\cos 45{}^{\circ}} = 52.6\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_versatz#Versatzdruck.unter_druck|Versatzdruck.unter_druck]]

## Themen

- [[Druck am Versatz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Stirn nimmt den waagrechten Teil der Kraft auf, und ihre Höhe quer zum Gurt ist
die Tiefe des Einschnitts. Je steiler die Strebe, desto kleiner dieser Teil: darum
steht der Kosinus im Nenner.
