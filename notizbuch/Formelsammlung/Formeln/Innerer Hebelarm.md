---
erzeugt: ce2f1d82f009
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Innerer Hebelarm»*

$$
z = d - \frac{a}{2}
$$

*In der Herleitung: «Innerer Hebelarm»*

$$
z = d_{2,x} - \frac{x}{3}
$$

*In der Herleitung: «Innerer Hebelarm»*

$$
z = d_x - t_c
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $d$ | – | mm | [[Statische Höhe]] |
| $a$ | – | mm | [[Tiefe des Spannungsblocks]] |
| $d_{2,x}$ | – | mm | [[Statische Höhe]] |
| $x$ | – | mm | [[Nulllinie des gerissenen Querschnitts]] |
| $d_x$ | – | mm | [[Statische Höhe]] |
| $t_c$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
z = d - \frac{a}{2} = 251\,\mathrm{mm} - \frac{36.9\,\mathrm{mm}}{2} = 232.6\,\mathrm{mm}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
z = d_{2,x} - \frac{x}{3} = 243.1\,\mathrm{mm} - \frac{108.5\,\mathrm{mm}}{3} = 206.9\,\mathrm{mm}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
z = d_x - t_c = 642\,\mathrm{mm} - 12\,\mathrm{mm} = 630\,\mathrm{mm}
$$

## Gebraucht von

- [[Aufnehmbares Moment der Bewehrung]]
- [[Biegewiderstand]]

## Im Code

- [[opencivil.fundament.gemeinsam#biegewiderstand_schreiben|biegewiderstand_schreiben]]
- [[opencivil.nachweis.mindestbewehrung#ZwaengungBiegung.protokoll_lage|ZwaengungBiegung.protokoll_lage]]

## Themen

- [[Biegung]]
- [[Sprödes Versagen]]
- [[Zwängung auf Biegung]]
- [[Obere Bewehrung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Betondruckspannung verläuft im gerissenen, elastischen Querschnitt
dreieckig – null in der Nulllinie, am grössten an der gedrückten Kante. Ihre
Resultierende liegt im Schwerpunkt des Dreiecks, bei $x/3$ vom Rand. Der
Hebelarm zur Bewehrung ist darum $d - x/3$.

Im Bruchzustand rechnet das Fundament mit dem Spannungsblock: über die Tiefe
$a$ steht überall $f_{cd}$, seine Resultierende liegt bei $a/2$ unter dem
gedrückten Rand, und der Hebelarm ist $d - a/2$
([[Tiefe des Spannungsblocks]]); im Beispiel
$542 - 29.1/2 = 527.4$ mm. Ist der Querschnitt am Schnitt kein Rechteck, etwa
mit geneigten Seiten oder an der Schräge eines Anzugs, liegt die
Resultierende im Schwerpunkt der gedrückten Fläche, $t_c$ unter dem
gedrückten Rand, und es gilt $z = d - t_c$.
