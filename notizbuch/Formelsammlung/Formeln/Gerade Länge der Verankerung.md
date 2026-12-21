---
erzeugt: 08573b93cbfd
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Gerade Länge bis vor den Rand»*

$$
l_g = \max\left[\frac{B_x}{2} - c_R - x_A;\ 0\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $B_x$ | Länge der Sohle in x | m | Vorgabe |
| $c_R$ | Überdeckung am Rand, vor den Stabenden | mm | Vorgabe |
| $x_A$ | – | m | [[Beginn der Verankerung]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
l_g = \max\left[\frac{B_x}{2} - c_R - x_A;\ 0\right] = \max\left[\frac{2.6\,\mathrm{m}}{2} - 50\,\mathrm{mm} - 1.3\,\mathrm{m};\ 0\right] = 0\,\mathrm{mm}
$$

## Gebraucht von

- [[Aufgebogener Schenkel]]

## Im Code

- [[opencivil.fundament.ausbildung#_stabende|_stabende]]

## Themen

- [[Fundament]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Von dort, wo die Verankerung beginnt ([[Beginn der Verankerung]]), bis zum
Stabende hat ein gerader Stab $l_g$ zur Verfügung: bis zum Rand der Sohle,
weniger die Überdeckung $c_R$ vor den Stabenden. Fasst diese Länge die
[[Verankerungslänge nach Näherungsstufe 2|Verankerungslänge]] für die volle
Fliesskraft, enden die Stäbe gerade; sonst sind sie am Rand aufgebogen
([[Aufgebogener Schenkel]]).

Im Beispiel beginnt die Verankerung erst am Rand, und gerade bleibt nichts.
Am breiten Streifen des Prüfprojekts, 3.0 m unter einer Wand von 250 mm,
bleiben $1.5\,\mathrm{m} - 50\,\mathrm{mm} - 1.007\,\mathrm{m} = 443$ mm,
mehr als die nötigen 292 mm: dort enden die Stäbe gerade. Den Querdruck der
Pressung, mit dem die nötige Länge kürzer sein dürfte, rechnet das Werkzeug
nicht an – nach Vorgabe, nicht nachgeschlagen.
