---
erzeugt: e8723b496a94
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Breite der Sohle»*

$$
B = a_V + d_o + a_H
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $a_V$ | Ausladung der Vorderseite nach unten | m | Vorgabe |
| $d_o$ | Breite der Mauer oben | m | Vorgabe |
| $a_H$ | Ausladung der Rückseite nach unten | m | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
B = a_V + d_o + a_H = 1.1\,\mathrm{m} + 0.5\,\mathrm{m} + 0.4\,\mathrm{m} = 2\,\mathrm{m}
$$

## Gebraucht von

- [[Gewicht einer Schwergewichtsmauer]]
- [[Grenzausmitte des Kippens am Streifen]]
- [[Grösste Pressung im Kern]]
- [[Kernweite am Streifen]]
- [[Kleinste Pressung im Kern]]

## Im Code

- [[opencivil.stuetzmauer.herleitung#breite_schreiben|breite_schreiben]]

## Themen

- [[Stützmauer]]
- [[Kippen]]
- [[Resultierende im Kern]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Oben ist die Mauer $d_o$ breit. Bis zur Sohle reicht die Vorderseite um
$a_V$ weiter nach vorn und die Rückseite um $a_H$ weiter nach hinten. Lehnt
sich die Mauer an den Boden, ist $a_H$ negativ und die Sohle um so viel
schmaler. Mit 0.5 m oben, 1.1 m vorn und 0.4 m hinten sind es 2.0 m.
