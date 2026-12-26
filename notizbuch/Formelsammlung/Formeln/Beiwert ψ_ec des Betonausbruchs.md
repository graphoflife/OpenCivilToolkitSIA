---
erzeugt: 6a57a65282a6
art: formel
tags: [formel]
normstelle: "SN EN 1992-4, 7.2.1.4, aus zweiter Hand"
---
> [!info] Normstelle
> SN EN 1992-4, 7.2.1.4, aus zweiter Hand

*In der Herleitung: «Beiwert, weil eine Reihe mehr zieht als die andere»*

$$
\psi_{ec} = \frac{1}{1 + \frac{2 \cdot e_N}{3 \cdot h_{ef}}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $e_N$ | – | mm | Zwischenwert |
| $h_{ef}$ | – | mm | [[Wirksame Tiefe eines Kopfbolzens]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\psi_{ec} = \frac{1}{1 + \frac{2 \cdot e_N}{3 \cdot h_{ef}}} = \frac{1}{1 + \frac{2 \cdot 10\,\mathrm{mm}}{3 \cdot 190\,\mathrm{mm}}} = 0.97
$$

## Gebraucht von

- [[Betonausbruch mehrerer Kopfbolzen]]

## Im Code

- [[opencivil.verbindungen.mittel.kopfbolzen#kegel_schreiben|kegel_schreiben]]

## Themen

- [[Beton auf Zug]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ziehen beide Reihen, aber die eine mehr, so liegt der Zug neben ihrer Mitte. Der
Kegel der stärker gezogenen Bolzen reisst dann früher; der Beiwert nimmt es vom
Widerstand der ganzen Gruppe weg.
