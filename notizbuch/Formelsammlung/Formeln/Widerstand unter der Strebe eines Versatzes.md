---
erzeugt: b151cba342e2
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 6.9.2.1, (116)"
---
> [!info] Normstelle
> SIA 265:2012, 6.9.2.1, (116)

*In der Herleitung: «Was der Gurt unter der ganzen Strebe trägt»*

$$
R_{\beta,d} = \eta_w \cdot f_{c,\alpha,d} \cdot b_K \cdot d
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\eta_w$ | Beiwert der Holzfeuchte | – | Vorgabe |
| $f_{c,\alpha,d}$ | – | N/mm² | [[Druckfestigkeit eines schiefen Stosses aus Holz]] |
| $b_K$ | – | mm | Zwischenwert |
| $d$ | Höhe der Strebe, quer zu ihrer Achse | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
R_{\beta,d} = \eta_w \cdot f_{c,\alpha,d} \cdot b_K \cdot d = 1 \cdot 3.27\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 160\,\mathrm{mm} = 73.1\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_versatz#Versatzdruck.unter_druck|Versatzdruck.unter_druck]]

## Themen

- [[Druck am Versatz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die ganze Strebe steht auf dem Gurt und drückt ihn unter ihrem Winkel zur Faser.
Eine niedrige, stark belastete Strebe scheitert hier und nicht an der Stirn.
