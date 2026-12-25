---
erzeugt: 61fa79301a73
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 4.6.2.1, (14)"
---
> [!info] Normstelle
> SIA 263:2013, 4.6.2.1, (14)

*In der Herleitung: «Der Steg der Stütze, bis er fliesst»*

$$
F_{w,Rd} = b_{w} \cdot t_{w,S} \cdot f_{yd}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b_{w}$ | – | mm | [[Mittragende Breite unter einem Flansch]] |
| $t_{w,S}$ | – | mm | Zwischenwert |
| $f_{yd}$ | Bemessungswert der Streckgrenze | N/mm² | [[Bemessungswert der Streckgrenze]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
F_{w,Rd} = b_{w} \cdot t_{w,S} \cdot f_{yd} = 110.7\,\mathrm{mm} \cdot 6.5\,\mathrm{mm} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 243.3\,\mathrm{kN}
$$

## Gebraucht von

- [[Flanschkraft auf Druck]]
- [[Flanschkraft auf Zug]]

## Im Code

- [[opencivil.verbindungen.arten.rahmenknoten#Rahmenknoten._stelle_schreiben|Rahmenknoten._stelle_schreiben]]
- [[opencivil.verbindungen.arten.stahlauflager#Stahlauflager|Stahlauflager._steg_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Kraft aus dem Flansch des Trägers verteilt sich im Flansch der Stütze und
geht dann durch ihren Steg. Der fliesst auf der Breite b_w, siehe
[[Mittragende Breite unter einem Flansch]]. Bei einer HEA ist das meist die
Schwachstelle des Knotens; Rippen heben sie.
