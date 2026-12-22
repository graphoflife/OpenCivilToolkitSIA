---
erzeugt: 83cbf77c2d01
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Statische Höhe der Lage unten, ab dem gedrückten Rand oben»*

$$
d_{2,x} = z_{2,x}
$$

*In der Herleitung: «Statische Höhe der Lage oben, ab dem gedrückten Rand unten»*

$$
d_{3,x} = h - z_{3,x}
$$

*In der Herleitung: «Statische Höhe»*

$$
d = d_u - c_W - \frac{\varnothing_{W,h}}{2}
$$

*In der Herleitung: «Statische Höhe, die Lage zuunterst»*

$$
d_x = h - c_u - \frac{\varnothing_x}{2}
$$

*In der Herleitung: «Statische Höhe, die Lage über der anderen»*

$$
d_y = h - c_u - \varnothing_x - \frac{\varnothing_y}{2}
$$

*In der Herleitung: «Statische Höhe, die Längseisen liegen aussen»*

$$
d = h_s - c_W - \varnothing_l - \frac{\varnothing_{W,h}}{2}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $z_{2,x}$ | – | mm | Zwischenwert, [[Schwerpunkt der zusammengefassten Lage]] |
| $h$ | Plattendicke | mm | Zwischenwert, Vorgabe |
| $z_{3,x}$ | – | mm | Zwischenwert |
| $d_u$ | Dicke der Wand unten, an der Fussplatte | m | Vorgabe |
| $c_W$ | Überdeckung der Wand, vorn und hinten | mm | Vorgabe |
| $\varnothing_{W,h}$ | Durchmesser der Bewehrung in der Wand hinten | mm | Vorgabe |
| $c_u$ | Überdeckung unten | mm | Vorgabe |
| $\varnothing_x$ | Durchmesser der Bewehrung unten in x | mm | Vorgabe |
| $\varnothing_y$ | Durchmesser der Bewehrung unten in y | mm | Vorgabe |
| $h_s$ | – | m | [[Dicke der Wand einer Stützmauer am Schnitt]] |
| $\varnothing_l$ | Durchmesser der Längseisen | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
d_{2,x} = z_{2,x} = 243.1\,\mathrm{mm}
$$

Mit den Zahlen aus dem Beispielprojekt:

$$
d_{3,x} = h - z_{3,x} = 300\,\mathrm{mm} - 53\,\mathrm{mm} = 247\,\mathrm{mm}
$$

Mit den Zahlen aus dem Beispielprojekt:

$$
d = d_u - c_W - \frac{\varnothing_{W,h}}{2} = 0.3\,\mathrm{m} - 40\,\mathrm{mm} - \frac{18\,\mathrm{mm}}{2} = 251\,\mathrm{mm}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
d_x = h - c_u - \frac{\varnothing_x}{2} = 0.6\,\mathrm{m} - 50\,\mathrm{mm} - \frac{16\,\mathrm{mm}}{2} = 542\,\mathrm{mm}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
d_y = h - c_u - \varnothing_x - \frac{\varnothing_y}{2} = 0.6\,\mathrm{m} - 50\,\mathrm{mm} - 16\,\mathrm{mm} - \frac{16\,\mathrm{mm}}{2} = 526\,\mathrm{mm}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
d = h_s - c_W - \varnothing_l - \frac{\varnothing_{W,h}}{2} = 0.5\,\mathrm{m} - 40\,\mathrm{mm} - 20\,\mathrm{mm} - \frac{20\,\mathrm{mm}}{2} = 430\,\mathrm{mm}
$$

## Gebraucht von

- [[Beiwert für den Querkraftwiderstand]]
- [[Bewehrungsgehalt]]
- [[Bewehrungsgehalt der Gegenseite]]
- [[Bezogene Druckzonenhöhe]]
- [[Dehnung der Zugbewehrung]]
- [[Innerer Hebelarm]]
- [[Momentengleichgewicht um die halbe Höhe]]
- [[Momentenwiderstand bei reiner Biegung]]
- [[Nulllinie des gerissenen Querschnitts]]
- [[Querkraftwiderstand je Meter Breite]]
- [[Vergrösserungsfaktor der gerissenen Platte]]
- [[Widerstand der Bügel]]
- [[Widerstand der Druckdiagonalen]]
- [[Wirksame Höhe ohne Abzug]]
- [[Wirksame Höhe, um die Einlage vermindert]]

## Im Code

- [[opencivil.fundament.gemeinsam#d_schreiben|d_schreiben]]
- [[opencivil.querschnitt.lagenaufbau#protokoll_statische_hoehe|protokoll_statische_hoehe]]
- [[opencivil.stuetzmauer.beton#d_schreiben|d_schreiben]]

## Themen

- [[Biegung und Normalkraft]]
- [[Verformung]]
- [[Kennzahlen]]
- [[Biegung]]
- [[Querkraft]]
- [[Druckzonenhöhe]]
- [[Sprödes Versagen]]
- [[Duktilität]]
- [[Zwängung auf Biegung]]
- [[Fundament]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Abstand vom gedrückten Rand bis zum Schwerpunkt der gezogenen
Bewehrung – der Hebelarm, an dem die Stahlkraft gegen die Druckzone
arbeitet. Eine untere Lage misst ab der Oberkante, $d = z$; eine obere ab der
Unterkante, $d = h - z$, denn bei negativem Moment liegt die Druckzone unten.
Liegen auf der gezogenen Seite mehrere Lagen, zählt ihr gemeinsamer
Schwerpunkt ([[Schwerpunkt der zusammengefassten Lage]]); bei der Querkraft
ohne Bügel verlangt die Norm das ausdrücklich (SIA 262, 4.3.3.2.2). Beim
Vergrösserungsfaktor der Durchbiegung beziehen sich beide Bewehrungsgehalte,
der gezogenen und der Gegenseite, auf dieses $d$ (SIA 262, 4.4.3.2.5).

$d$ steckt in fast jedem Widerstand: im Momentenwiderstand, im
Bewehrungsgehalt, in der Querkraft und in der Duktilität.

Im Fundament liegen die beiden unteren Lagen übereinander: die in x
zuunterst, $d_x = h - c_u - \varnothing_x/2$, die in y auf ihr,
$d_y = h - c_u - \varnothing_x - \varnothing_y/2$. Beim Streifen ist x
quer zur Wand: die Stäbe, die tragen, liegen zuunterst.
