---
erzeugt: 4d89951f4253
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 5.1.1.2; 5.1.3.1"
---
> [!info] Normstelle
> SIA 263:2013, 5.1.1.2; 5.1.3.1

*In der Herleitung: «Moment, das die Platte plastisch trägt»*

$$
M_{p,Rd} = \frac{b_t \cdot t^{2}}{4} \cdot f_{yd}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b_t$ | – | mm | Zwischenwert |
| $t$ | Dicke der Fussplatte | mm | Vorgabe |
| $f_{yd}$ | Bemessungswert der Streckgrenze | N/mm² | [[Bemessungswert der Streckgrenze]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
M_{p,Rd} = \frac{b_t \cdot t^{2}}{4} \cdot f_{yd} = \frac{200\,\mathrm{mm} \cdot \left(30\,\mathrm{mm}\right)^{2}}{4} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 15.21\,\mathrm{kNm}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_ankerplatte#Ankerplattenbiegung.an_der_platte|Ankerplattenbiegung.an_der_platte]]
- [[opencivil.verbindungen.nachweise_einspannung#Plattenbiegung.fall|Plattenbiegung.fall]]

## Themen

- [[Biegung der Fussplatte]]
- [[Biegung der Ankerplatte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Über die ganze Dicke fliesst der Stahl, oben gezogen, unten gedrückt. Der Hebelarm
ist die halbe Dicke. Elastisch wären es nur zwei Drittel davon.
