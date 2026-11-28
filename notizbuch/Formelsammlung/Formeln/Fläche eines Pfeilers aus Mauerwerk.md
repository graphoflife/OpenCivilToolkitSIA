---
erzeugt: 6a4fc0c8345f
art: formel
tags: [formel]
normstelle: "SIA 266:2015, 4.6.2.5, Gl. (26)"
---
> [!info] Normstelle
> SIA 266:2015, 4.6.2.5, Gl. (26)

*In der Herleitung: «Fläche des Pfeilers»*

$$
A = b \cdot t_w
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b$ | Breite des Pfeilers | mm | Zwischenwert |
| $t_w$ | Dicke der Wand | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
A = b \cdot t_w = 800\,\mathrm{mm} \cdot 175\,\mathrm{mm} = 140000\,\mathrm{mm}^{2}
$$

## Im Code

- [[opencivil.mauerwerk.brand#_pfeiler|_pfeiler]]

## Themen

- [[Mauerwerk]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Querschnittsfläche eines Pfeilers, Breite mal Dicke der Wand. Im Brand
misst Gl. (26) sie an einer Mindestfläche derselben Form:
$b \cdot t_w \ge b_F \cdot t_F$. Ein schmaler Pfeiler erwärmt sich auch
von seinen Leibungen her, und es braucht genug Fläche, die kühl bleibt.

Die Bezugsbreite $b_F$ ist 500 mm für allseitig verputzte Pfeiler und für
unverputzte aus Kalksandstein (MK), 600 mm für unverputzte aus den übrigen
Sorten (4.6.2.5); $t_F$ ist die Dicke, die nach 4.6.2.2 gilt.

Ein beidseitig verputzter Pfeiler gilt im Werkzeug als allseitig
verputzt, wenn auch seine Stossfugen vollfugig sind – wie bei den Werten
der Tabelle 10 mit Verputz (4.6.2.4); das ist nicht nachgeschlagen.
