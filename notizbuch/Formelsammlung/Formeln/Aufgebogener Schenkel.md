---
erzeugt: 08e354b5302e
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Am Rand aufgebogen: Der lotrechte Schenkel bringt den Rest»*

$$
l_s = l_{bd} - l_g
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $l_{bd}$ | – | mm | [[Verankerungslänge nach Näherungsstufe 2]] |
| $l_g$ | – | mm | [[Gerade Länge der Verankerung]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
l_s = l_{bd} - l_g = 469\,\mathrm{mm} - 0\,\mathrm{mm} = 469\,\mathrm{mm}
$$

## Im Code

- [[opencivil.fundament.ausbildung#_stabende|_stabende]]

## Themen

- [[Fundament]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Fasst die gerade Länge bis vor den Rand die Verankerung nicht, biegt das
Werkzeug den Stab am Rand nach oben. Der lotrechte Schenkel bringt, was
gerade fehlt: $l_s = l_{bd} - l_g$, mit der
[[Verankerungslänge nach Näherungsstufe 2|Verankerungslänge]] für die volle
Fliesskraft, $\sigma_{sd} = f_{yd}$, auch wo der Stab weniger trägt. Der
Schenkel reicht höchstens von der unteren bis zur oberen Überdeckung, an der
Höhe des Rands; ohne obere Bewehrung gilt oben ebenfalls $c_u$. Fehlt dann
noch etwas, läuft der Stab oben weiter, und reicht auch die ganze Breite
nicht, sagt es ein Hinweis. Dass der Bogen zur Länge zählt, ist nach
Vorgabe, nicht nachgeschlagen.

Im Beispiel beginnt die Verankerung erst am Rand
([[Beginn der Verankerung]]): gerade bleibt nichts, und der Schenkel bringt
die ganzen 469 mm. Platz hätte er für $600 - 50 - 40 = 510$ mm.
