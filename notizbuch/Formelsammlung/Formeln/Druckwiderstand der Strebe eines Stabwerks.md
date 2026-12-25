---
erzeugt: 0b3414ef1e4c
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.2.1.7"
---
> [!info] Normstelle
> SIA 262:2025, 4.2.1.7

*In der Herleitung: «Was die Strebe trägt»*

$$
D_{Rd} = w_S \cdot b_S \cdot f_{c,S}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $w_S$ | – | mm | [[Dicke der Strebe an der Lagerplatte]] |
| $b_S$ | – | mm | [[Breite der Strebe an der Lagerplatte]] |
| $f_{c,S}$ | – | N/mm² | [[Druckfestigkeit einer Strebe]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
D_{Rd} = w_S \cdot b_S \cdot f_{c,S} = 171.9\,\mathrm{mm} \cdot 284\,\mathrm{mm} \cdot 11\,\mathrm{N}/\mathrm{mm}^{2} = 537\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_stabwerk#Strebe.im_stabwerk|Strebe.im_stabwerk]]

## Themen

- [[Schräge Strebe]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Dicke mal Breite mal Festigkeit, dort, wo die Strebe am schmalsten ist: unter
der Last. Weiter unten wird sie breiter.
