---
erzeugt: a3eebaf175b6
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 6.6.2.3"
---
> [!info] Normstelle
> SIA 263:2013, 6.6.2.3

*In der Herleitung: «Was der Steg des Trägers vom Moment trägt»*

$$
M_{w,Rd} = \frac{t_{w,T} \cdot \left(z\right)^{2}}{6} \cdot f_{yd}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $t_{w,T}$ | – | mm | Zwischenwert |
| $z$ | – | mm | [[Hebelarm eines Rahmenknotens]] |
| $f_{yd}$ | Bemessungswert der Streckgrenze | N/mm² | [[Bemessungswert der Streckgrenze]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
M_{w,Rd} = \frac{t_{w,T} \cdot \left(z\right)^{2}}{6} \cdot f_{yd} = \frac{7.1\,\mathrm{mm} \cdot \left(289.3\,\mathrm{mm}\right)^{2}}{6} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 33.5\,\mathrm{kNm}
$$

## Im Code

- [[opencivil.verbindungen.arten.rahmenknoten#Rahmenknoten.form_schreiben|Rahmenknoten.form_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Naht am Steg macht mit, aber nur elastisch: ihre Spannung wächst von der
Mitte bis zum Flansch gerade an. Darum das Widerstandsmoment eines Rechtecks, t
· z²/6. Bei einem IPE sind das etwa 15 % des Ganzen; der Rest geht durch die
Flansche, siehe [[Biegewiderstand eines Rahmenknotens]].
