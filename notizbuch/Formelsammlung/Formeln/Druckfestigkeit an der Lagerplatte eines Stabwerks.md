---
erzeugt: e068cedf7d48
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.2.1.7"
---
> [!info] Normstelle
> SIA 262:2025, 4.2.1.7

*In der Herleitung: «Festigkeit an der Lagerplatte: das Zugband quert den Druck rechtwinklig»*

$$
f_{c,L} = 0.8 \cdot f_{cd}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_{cd}$ | Bemessungswert der Betondruckfestigkeit | N/mm² | [[Bemessungswert der Betondruckfestigkeit]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
f_{c,L} = 0.8 \cdot f_{cd} = 0.8 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} = 16\,\mathrm{N}/\mathrm{mm}^{2}
$$

## Gebraucht von

- [[Druckwiderstand an der Lagerplatte eines Stabwerks]]

## Im Code

- [[opencivil.verbindungen.nachweise_stabwerk#Lagerdruck.fall|Lagerdruck.fall]]

## Themen

- [[Druck an der Lagerplatte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Unter der Lagerplatte drückt die Last senkrecht auf die Stäbe des Zugbands.
Liegt die Bewehrung rechtwinklig zum Druck, gilt k_c = 0.8. Dass sich der Druck
im Beton ausbreiten kann und örtlich mehr ginge, zählt nicht: vorn fehlt dafür
der Beton.
