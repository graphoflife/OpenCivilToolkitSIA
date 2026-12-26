---
erzeugt: aad98f8b58f8
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.3.4.3.2"
---
> [!info] Normstelle
> SIA 262:2025, 4.3.4.3.2

*In der Herleitung: «Was der Verguss unter der Stütze trägt»*

$$
N_{Rd} = h \cdot b \cdot f_{Rd}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $h$ | Höhe der Stütze, in der Richtung der Querkraft | mm | Vorgabe |
| $b$ | Breite der Stütze, quer zur Querkraft | mm | Vorgabe |
| $f_{Rd}$ | – | N/mm² | [[Druckfestigkeit eines Vergusses]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
N_{Rd} = h \cdot b \cdot f_{Rd} = 400\,\mathrm{mm} \cdot 400\,\mathrm{mm} \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} = 1920\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_koecher#Fussdruck.fall|Fussdruck.fall]]

## Themen

- [[Druck unter dem Fuss der Stütze]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Fläche der Stütze, mal was im Verguss drücken darf. Die ganze Normalkraft
geht hier durch: was über die Seiten in den Köcher ginge, ist nicht abgezogen.
