---
erzeugt: 41b81b7175f0
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Vom inneren Rand der Lagerplatte bis zum Ende der Stäbe»*

$$
l_{vorh} = l_K - a_c + \frac{l_P}{2} - c
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $l_K$ | Wie weit die Konsole vor die Stütze steht | mm | Vorgabe |
| $a_c$ | Abstand der Last von der Stütze | mm | Vorgabe |
| $l_P$ | Länge der Lagerplatte, in der Richtung der Konsole | mm | Vorgabe |
| $c$ | Überdeckung des Zugbands, oben, zur Seite und vorn | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
l_{vorh} = l_K - a_c + \frac{l_P}{2} - c = 300\,\mathrm{mm} - 150\,\mathrm{mm} + \frac{150\,\mathrm{mm}}{2} - 35\,\mathrm{mm} = 190\,\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_stabwerk#Zugbandlaenge.im_stabwerk|Zugbandlaenge.im_stabwerk]]

## Themen

- [[Verankerung des Zugbands]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Vorn beginnt die Verankerung am inneren Rand der Lagerplatte: dort trifft die
Strebe die Stäbe. Von da bis zum Ende der Stäbe, um die Überdeckung hinter dem
vorderen Rand der Konsole.
