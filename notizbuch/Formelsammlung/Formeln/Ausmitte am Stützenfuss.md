---
erzeugt: 48d53d9efad5
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Wie weit der Druck neben die Mitte rückt»*

$$
e = \frac{M_{K,Ed}}{N_{Ed}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $M_{K,Ed}$ | – | kNm | Zwischenwert |
| $N_{Ed}$ | – | kN | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
e = \frac{M_{K,Ed}}{N_{Ed}} = \frac{4.4\,\mathrm{kNm}}{900\,\mathrm{kN}} = 4.9\,\mathrm{mm}
$$

## Gebraucht von

- [[Streifen ohne Pressung unter einer Fussplatte]]

## Im Code

- [[opencivil.verbindungen.nachweise_fuss#Fussdruck._neben_der_mitte|Fussdruck._neben_der_mitte]]

## Themen

- [[Druck unter der Fussplatte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Eine Knagge gibt die Querkraft tiefer ab, als sie ankommt. Dabei entsteht das
Moment $V \cdot z_K$. Der Druck hält es, indem er um $e$ neben die Mitte rückt.
