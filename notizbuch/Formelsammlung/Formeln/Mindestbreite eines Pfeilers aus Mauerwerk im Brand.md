---
erzeugt: 8643e063e287
art: formel
tags: [formel]
normstelle: "SIA 266:2015, 4.6.2.5, Gl. (25)"
---
> [!info] Normstelle
> SIA 266:2015, 4.6.2.5, Gl. (25)

*In der Herleitung: «Mindestbreite des Pfeilers im Brand»*

$$
b_{min} = 2.5 \cdot t_F
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $t_F$ | Mindestdicke im Brand | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
b_{min} = 2.5 \cdot t_F = 2.5 \cdot 115\,\mathrm{mm} = 288\,\mathrm{mm}
$$

## Im Code

- [[opencivil.mauerwerk.brand#_pfeiler|_pfeiler]]

## Themen

- [[Mauerwerk]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein tragender Pfeiler, schmaler als 1 m, wird im Brand auch von der Seite
erwärmt. Darum muss er ausser der Dicke $t_F$ auch eine Breite von
mindestens $2.5 \cdot t_F$ haben (Gl. (25)) und genug Fläche
([[Fläche eines Pfeilers aus Mauerwerk]]).

Als Pfeiler zählt im Werkzeug jedes Stück Wand zwischen Öffnungen oder
neben einer, das schmaler ist als 1 m. Er gilt als tragend, nicht
raumabschliessend – Zeile R der Tabelle 10, auch in einer
raumabschliessenden Wand –, und $t_F$ ist das, welches nach 4.6.2.2 gilt.
Beides ist nicht nachgeschlagen.
