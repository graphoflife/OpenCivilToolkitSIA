---
erzeugt: a77119b354d9
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Der Druck in ihm»*

$$
C_{Ed} = b_c \cdot y \cdot f_{cd}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b_c$ | – | mm | Zwischenwert |
| $y$ | – | mm | [[Höhe des gedrückten Streifens an einer Ankerplatte]] |
| $f_{cd}$ | Bemessungswert der Betondruckfestigkeit | N/mm² | [[Bemessungswert der Betondruckfestigkeit]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
C_{Ed} = b_c \cdot y \cdot f_{cd} = 107\,\mathrm{mm} \cdot 7.2\,\mathrm{mm} \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} = 15.5\,\mathrm{kN}
$$

## Gebraucht von

- [[Zug der Kopfbolzen neben Druck]]

## Im Code

- [[opencivil.verbindungen.nachweise_ankerplatte#druck_schreiben|druck_schreiben]]

## Themen

- [[Druck unter der Ankerplatte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Das Blech dreht die Platte, und an seinem Ende drückt sie auf den Beton. Der
Streifen ist so hoch, wie es das Gleichgewicht braucht, und drückt überall mit
f_cd.
