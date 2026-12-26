---
erzeugt: 96b6a69d4079
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Was der Beton dort trägt»*

$$
C_{Rd} = b_c \cdot y_{max} \cdot f_{cd}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b_c$ | – | mm | Zwischenwert |
| $y_{max}$ | – | mm | [[Platz für den Druck unter einer Ankerplatte]], [[Platz für den Druck unter einer Ankerplatte ohne Zug]] |
| $f_{cd}$ | Bemessungswert der Betondruckfestigkeit | N/mm² | [[Bemessungswert der Betondruckfestigkeit]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
C_{Rd} = b_c \cdot y_{max} \cdot f_{cd} = 107\,\mathrm{mm} \cdot 130\,\mathrm{mm} \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} = 278.1\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_ankerplatte#Ankerplattendruck.an_der_platte|Ankerplattendruck.an_der_platte]]

## Themen

- [[Druck unter der Ankerplatte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

So viel trägt der Beton, wenn der gedrückte Streifen allen Platz braucht, den er
auf seiner Seite hat.
