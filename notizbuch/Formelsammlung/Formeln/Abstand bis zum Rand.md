---
erzeugt: aba85d5079bc
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Von der Achse bis zum Rand in x»*

$$
r_{sx} = \frac{B_x}{2}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $B_x$ | Länge der Sohle in x | m | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
r_{sx} = \frac{B_x}{2} = \frac{2.6\,\mathrm{m}}{2} = 1.3\,\mathrm{m}
$$

## Gebraucht von

- [[Rotation des Fundaments]]

## Im Code

- [[opencivil.fundament.durchstanzen#_psi_schreiben|_psi_schreiben]]

## Themen

- [[Durchstanzen]]
- [[Durchstanzen der Bodenplatte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Wie stark sich das Fundament über der Stütze verdreht, hängt am Abstand $r_s$
von der Stützenachse bis dorthin, wo das Moment null wird. In einer Decke
liegt diese Stelle im Feld; im Fundament ist es der freie Rand der Sohle, denn
jenseits von ihm wirkt nichts mehr. Das Werkzeug setzt darum je Richtung
$r_s = B/2$, im Beispiel $r_{sx} = 2.6/2 = 1.3$ m und $r_{sy} = 1.1$ m.

Dazu nimmt es $m_{sd}/m_{Rd} = 1$ wie in Näherungsstufe 1; beides nach
Vorgabe, nicht nachgeschlagen. Damit gibt $r_s$ die
[[Rotation des Fundaments]] je Richtung, und die grössere gilt
([[Massgebende Rotation]]). Ein breites, flaches Fundament dreht sich darum
mehr als ein gedrungenes.
