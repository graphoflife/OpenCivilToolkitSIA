---
erzeugt: ae89c4a0752e
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Gerade Länge bis vor den Rand»*

$$
l_{g} = \frac{B}{2} - c_R - x_A
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $B$ | Breite der Sohle | m | Vorgabe |
| $c_R$ | Überdeckung am Rand, vor den Stabenden | mm | Vorgabe |
| $x_A$ | – | m | [[Beginn der Verankerung]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
l_{g} = \frac{B}{2} - c_R - x_A = \frac{3\,\mathrm{m}}{2} - 50\,\mathrm{mm} - 1.007\,\mathrm{m} = 443\,\mathrm{mm}
$$

## Im Code

- [[opencivil.fundament.konstruktiv#Verankerung.ein_teil|Verankerung.ein_teil]]

## Themen

- [[Verankerung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Von dort, wo die Verankerung beginnt ([[Beginn der Verankerung]]), bis zum
Stabende hat ein gerader Stab $l_g$ zur Verfügung: bis zum Rand der Sohle,
weniger die Überdeckung $c_R$ vor den Stabenden. Im Beispiel
$1.5\,\mathrm{m} - 50\,\mathrm{mm} - 1.007\,\mathrm{m} = 443\,\mathrm{mm}$.
Diese Länge muss die nötige
[[Verankerungslänge nach Näherungsstufe 2|Verankerungslänge]] erreichen; mit
Endhaken darf die um $15 \cdot \varnothing$ kürzer sein
(SIA 262:2025, 5.2.5.8), aufgebogen zählt der lotrechte Schenkel dazu
([[Vorhandene Länge]]).

Beginnt die Verankerung erst am Rand, bleibt gerade nichts, und es braucht
aufgebogene Stäbe. Den Querdruck der Pressung, mit dem die nötige Länge kürzer
sein dürfte, rechnet das Werkzeug nicht an – nach Vorgabe, nicht
nachgeschlagen.
