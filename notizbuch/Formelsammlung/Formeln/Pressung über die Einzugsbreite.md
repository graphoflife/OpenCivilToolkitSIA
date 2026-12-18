---
erzeugt: 870b456b425e
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Pressung, gleichmässig über die Einzugsbreite»*

$$
q = \frac{N_d}{b_E}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $N_d$ | – | kN/m | Zwischenwert |
| $b_E$ | Einzugsbreite der Bodenplatte | m | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
q = \frac{N_d}{b_E} = \frac{200\,\mathrm{kN}/\mathrm{m}}{5\,\mathrm{m}} = 40\,\mathrm{kN}/\mathrm{m}^{2}
$$

## Gebraucht von

- [[Querkraft in der Platte]]

## Im Code

- [[opencivil.fundament.querkraft#QuerkraftPlatte.ein_teil|QuerkraftPlatte.ein_teil]]

## Themen

- [[Querkraft der Bodenplatte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Steht eine Wand auf einem Streifen, der als Vertiefung in einer Bodenplatte
liegt, trägt auch die Platte daneben mit: die Last verteilt sich über die
Einzugsbreite $b_E$. Das Werkzeug nimmt an, dass der Boden unter dieser Breite
gleichmässig drückt, $q = N_d/b_E$ – im Beispiel
$200\,\mathrm{kN/m}/5\,\mathrm{m} = 40\,\mathrm{kN/m^2}$ –, nach Vorgabe,
nicht nachgeschlagen.

Was davon jenseits des Schnitts in der Platte liegt, $0.5 \cdot d$ vor der
einspringenden Ecke, an der die Platte an die Vertiefung stösst, geht als
Querkraft durch die Platte ([[Querkraft in der Platte]]). Die Einzugsbreite
gibt man selbst ein: die Breite von Streifen und Platte zusammen, über die
sich die Last der Wand verteilt.
