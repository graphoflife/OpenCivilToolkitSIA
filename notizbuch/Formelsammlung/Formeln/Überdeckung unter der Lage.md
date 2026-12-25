---
erzeugt: 1c87bbbc3b09
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

$$
c_y = c_u + \varnothing_x
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $c_u$ | Überdeckung unten | mm | Vorgabe |
| $\varnothing_x$ | Durchmesser der Bewehrung unten in x | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
c_y = c_u + \varnothing_x = 50\,\mathrm{mm} + 16\,\mathrm{mm} = 66\,\mathrm{mm}
$$

## Gebraucht von

- [[Rechnerische Überdeckung für die Verankerung]]

## Im Code

- [[opencivil.fundament.ausbildung#_stabende|_stabende]]

## Themen

- [[Fundament]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Unten liegen zwei Lagen übereinander, je eine für x und für y. Die untere
liegt auf der Überdeckung $c_u$; die obere liegt auf der unteren, und
zwischen ihr und der Unterseite steht zusätzlich deren Durchmesser. Für die
[[Rechnerische Überdeckung für die Verankerung|rechnerische Überdeckung]]
der oberen Lage zählt darum $c_y = c_u + \varnothing$ der unteren; für die
untere gilt $c_y = c_u$ ohne eigene Zeile.

Im Beispiel: $50 + 16 = 66$ mm. Am Ergebnis ändert das dort nichts: die
seitliche Überdeckung von 50 mm bleibt kleiner, und $c_d$ ist 50 mm.
