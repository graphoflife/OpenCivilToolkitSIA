---
erzeugt: 52293e2299f1
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Fläche des Rohrs ohne die beiden Schlitze»*

$$
A_{net} = A_R - 2 \cdot s_R \cdot t_R
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $A_R$ | – | mm² | Zwischenwert |
| $s_R$ | Breite des Schlitzes im Rohr | mm | Vorgabe |
| $t_R$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
A_{net} = A_R - 2 \cdot s_R \cdot t_R = 1873\,\mathrm{mm}^{2} - 2 \cdot 14\,\mathrm{mm} \cdot 5\,\mathrm{mm} = 1733\,\mathrm{mm}^{2}
$$

## Gebraucht von

- [[Druck im geschlitzten Rohr]]
- [[Zug im geschlitzten Rohr]]

## Im Code

- [[opencivil.verbindungen.nachweise_rohr#RohrAmSchlitz.fall|RohrAmSchlitz.fall]]

## Themen

- [[Rohr am Schlitz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Schlitz geht durch zwei Wände. Es fehlt darum zweimal seine Breite mal die
Dicke der Wand.
