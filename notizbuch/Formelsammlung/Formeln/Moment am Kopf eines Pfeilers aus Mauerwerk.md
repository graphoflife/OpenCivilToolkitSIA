---
erzeugt: e9532ae34a1a
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Moment in der Wandebene am Kopf des Pfeilers»*

$$
M_{z1} = M_z - V \cdot h
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $M_z$ | Moment in der Wandebene am Fuss | kNm | Zwischenwert |
| $V$ | Querkraft des Pfeilers | kN | Zwischenwert |
| $h$ | Höhe des Pfeilers | m | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
M_{z1} = M_z - V \cdot h = 39\,\mathrm{kNm} - 15\,\mathrm{kN} \cdot 2.6\,\mathrm{m} = 0\,\mathrm{kNm}
$$

## Gebraucht von

- [[Stockwerksverschiebung einer Wand aus Mauerwerk]]

## Im Code

- [[opencivil.mauerwerk.gebrauch#Stockwerksverschiebung.stelle|Stockwerksverschiebung.stelle]]

## Themen

- [[Mauerwerk]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Gl. (22) und (23) sehen den Pfeiler als Kragarm, der am Kopf neben der
Querkraft $V$ ein Moment $M_{z1}$ trägt. Die Scheibe gibt dem Werkzeug
Querkraft und Moment am Fuss; am Kopf bleibt davon
$M_{z1} = M_z - V \cdot h$.

- Ein Pfeiler, über dem keine Öffnung liegt, ist ein Kragarm:
  $M_z = V \cdot h$ und $M_{z1} = 0$.
- Hält der starre Teil über den Öffnungen die Köpfe fest, dreht er sie
  zurück, und $M_{z1}$ wirkt gegen $V \cdot h$. Ist der Pfeiler oben und
  unten eingespannt, ist $M_{z1} = -V \cdot h/2$: Gl. (22) gibt dann die
  Biegung $V h^3/(E_{xk} l_w^3 t_w)$, ein Viertel der des Kragarms.
