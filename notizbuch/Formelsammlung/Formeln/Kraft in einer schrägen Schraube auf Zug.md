---
erzeugt: 840318008b1a
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Zug in einer Schraube: alle zusammen heben V»*

$$
F_{ax,Ed} = \frac{V_{Ed}}{n_1 \cdot \sin \alpha}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $V_{Ed}$ | – | kN | Zwischenwert |
| $n_1$ | – | – | Zwischenwert |
| $\alpha$ | Winkel zwischen Schraube und Achse des Nebenträgers | ° | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
F_{ax,Ed} = \frac{V_{Ed}}{n_1 \cdot \sin \alpha} = \frac{8\,\mathrm{kN}}{2 \cdot \sin 45{}^{\circ}} = 5.66\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_vollgewinde#_schraubenkraft|_schraubenkraft]]

## Themen

- [[Gewinde im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Stehen alle Schrauben gleich, heben sie die Querkraft allein: jede bekommt $V/(n
\sin\alpha)$ als Zug. Ihr waagrechter Anteil zieht die Hölzer zusammen, der
Druck in der Fuge hält ihm das Gleichgewicht.
