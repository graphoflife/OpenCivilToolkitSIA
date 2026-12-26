---
erzeugt: c7598b8e08d5
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 5.1.4.1"
---
> [!info] Normstelle
> SIA 263:2013, 5.1.4.1

*In der Herleitung: «Was der Steg der Stütze auf Schub trägt»*

$$
V_{S,Rd} = \frac{\tau_z \cdot A_{v,z}}{\gamma_{M1}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\tau_z$ | – | N/mm² | Zwischenwert |
| $A_{v,z}$ | – | mm² | Zwischenwert |
| $\gamma_{M1}$ | Widerstandsbeiwert für Festigkeits- und Stabilitätsnachweise | – | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
V_{S,Rd} = \frac{\tau_z \cdot A_{v,z}}{\gamma_{M1}} = \frac{205\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1808\,\mathrm{mm}^{2}}{1.05} = 353\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.arten.stahlknoten#Stahlknoten.form_schreiben|Stahlknoten.form_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

In der Ebene des Stegs trägt der Steg den Schub, quer dazu tragen ihn die
Flansche.
