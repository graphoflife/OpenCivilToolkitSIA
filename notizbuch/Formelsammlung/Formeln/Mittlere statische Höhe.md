---
erzeugt: 4321f0d20389
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.3.6.2.1"
---
> [!info] Normstelle
> SIA 262:2025, 4.3.6.2.1

*In der Herleitung: «Statische Höhe bis zur Mitte beider unteren Lagen»*

$$
d_v = h - c_u - \frac{3 \cdot \varnothing_x + \varnothing_y}{4}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $h$ | Höhe des Fundaments an der Stütze oder Wand | m | Vorgabe |
| $c_u$ | Überdeckung unten | mm | Vorgabe |
| $\varnothing_x$ | Durchmesser der Bewehrung unten in x | mm | Vorgabe |
| $\varnothing_y$ | Durchmesser der Bewehrung unten in y | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
d_v = h - c_u - \frac{3 \cdot \varnothing_x + \varnothing_y}{4} = 0.6\,\mathrm{m} - 50\,\mathrm{mm} - \frac{3 \cdot 16\,\mathrm{mm} + 16\,\mathrm{mm}}{4} = 534\,\mathrm{mm}
$$

## Gebraucht von

- [[Beginn der Verankerung]]
- [[Durchstanzwiderstand]]
- [[Rotation des Fundaments]]

## Im Code

- [[opencivil.fundament.gemeinsam#d_mittel_schreiben|d_mittel_schreiben]]

## Themen

- [[Durchstanzen]]
- [[Verankerung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Unten liegen zwei Lagen übereinander: die zuunterst mit
$d = h - c_u - \varnothing_x/2$, die andere um einen Durchmesser höher,
$d = h - c_u - \varnothing_x - \varnothing_y/2$. Beim Durchstanzen tragen
beide Richtungen zugleich; massgebend ist darum die statische Höhe bis zur
Mitte zwischen den beiden Lagen (SIA 262:2025, 4.3.6.2.1), ihr Mittel. Im
Beispiel $600 - 50 - (3 \cdot 16 + 16)/4 = 534$ mm.

Welche Lage zuunterst liegt, wählt man; ihr Durchmesser steht in der Formel
mit dem Faktor 3, im Beispiel $\varnothing_x$. Mit $d_v$ rechnen der
Nachweisschnitt $d_v/2$ um die Stütze, der Widerstand, die Rotation und der
[[Beginn der Verankerung]].
