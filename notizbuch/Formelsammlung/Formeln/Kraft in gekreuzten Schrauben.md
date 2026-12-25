---
erzeugt: cc9deebb66c4
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Kraft in der am stärksten belasteten Schraube»*

$$
F_{ax,Ed} = \frac{V_{Ed}}{2 \cdot n_1 \cdot \sin \alpha} + \frac{N_{Ed}}{2 \cdot n_1 \cdot \cos \alpha}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $V_{Ed}$ | – | kN | Zwischenwert |
| $n_1$ | – | – | Zwischenwert |
| $\alpha$ | Winkel zwischen Schraube und Achse des Nebenträgers | ° | Vorgabe |
| $N_{Ed}$ | – | kN | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  F_{ax,Ed} &= \frac{V_{Ed}}{2 \cdot n_1 \cdot \sin \alpha} + \frac{N_{Ed}}{2 \cdot n_1 \cdot \cos \alpha} \\
  &= \frac{12\,\mathrm{kN}}{2 \cdot 2 \cdot \sin 45{}^{\circ}} + \frac{0\,\mathrm{kN}}{2 \cdot 2 \cdot \cos 45{}^{\circ}} \\
  &= 4.24\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_vollgewinde#_schraubenkraft|_schraubenkraft]]

## Themen

- [[Gewinde im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein Paar trägt wie zwei Stäbe eines kleinen Fachwerks: eine Schraube zieht, die
andere drückt. Jede wirkt nur in ihrer Achse. $V$ verteilt sich über
$\sin\alpha$ auf beide gleich, $N$ über $\cos\alpha$ belastet die eine mehr und
entlastet die andere.

$n_1$ zählt die Schrauben einer Richtung, also die Paare. Je steiler sie stehen,
desto kleiner ist die Kraft aus $V$ und desto grösser die aus $N$.
