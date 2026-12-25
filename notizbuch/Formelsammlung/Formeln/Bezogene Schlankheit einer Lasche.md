---
erzeugt: 2bdff76cfee7
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 4.5.1.3, (7)"
---
> [!info] Normstelle
> SIA 263:2013, 4.5.1.3, (7)

*In der Herleitung: «Bezogene Schlankheit zwischen den Schrauben»*

$$
\bar\lambda_{L} = \frac{\sqrt{12} \cdot L_K}{\pi \cdot t_{L}} \cdot \sqrt{\frac{f_y}{E_a}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $L_K$ | – | mm | Zwischenwert |
| $t_{L}$ | – | mm | Zwischenwert |
| $f_y$ | Streckgrenze | N/mm² | Vorgabe |
| $E_a$ | Elastizitätsmodul des Baustahls | N/mm² | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\bar\lambda_{L} = \frac{\sqrt{12} \cdot L_K}{\pi \cdot t_{L}} \cdot \sqrt{\frac{f_y}{E_a}} = \frac{\sqrt{12} \cdot 90\,\mathrm{mm}}{\pi \cdot 12\,\mathrm{mm}} \cdot \sqrt{\frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{210000\,\mathrm{N}/\mathrm{mm}^{2}}} = 0.34
$$

## Im Code

- [[opencivil.verbindungen.nachweise_stoss#Laschendruck._knicken|Laschendruck._knicken]]

## Themen

- [[Druck in den Laschen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Zwischen den Schrauben beidseits der Fuge steht die Lasche frei: ein kurzer
Streifen, der wie ein Stab ausweichen kann. Der Trägheitsradius eines Rechtecks
ist t/√12. Als Knicklänge gilt der ganze Abstand der Schrauben, als wären sie
Gelenke; das liegt auf der sicheren Seite.
