---
erzeugt: dfbcf651d432
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Fläche, die drückt»*

$$
A_{red} = A_{eff} - B_{r} \cdot \delta
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $A_{eff}$ | – | mm² | Zwischenwert |
| $B_{r}$ | – | mm | Zwischenwert |
| $\delta$ | – | mm | [[Streifen ohne Pressung unter einer Fussplatte]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
A_{red} = A_{eff} - B_{r} \cdot \delta = 82144\,\mathrm{mm}^{2} - 300\,\mathrm{mm} \cdot 8.9\,\mathrm{mm} = 79475\,\mathrm{mm}^{2}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_fuss#Fussdruck._neben_der_mitte|Fussdruck._neben_der_mitte]]

## Themen

- [[Druck unter der Fussplatte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Rückt der Druck neben die Mitte, drückt am anderen Rand ein Streifen nicht mehr.
Wie breit er ist, sagt [[Streifen ohne Pressung unter einer Fussplatte]].
