---
erzeugt: 91e543ffc8b1
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.3.6.4.4"
---
> [!info] Normstelle
> SIA 262:2025, 4.3.6.4.4

*In der Herleitung: «Abstand zum Momentennullpunkt in x»*

$$
r_{sx} = 0.22 \cdot l_x
$$

*In der Herleitung: «Abstand zum Momentennullpunkt, aus der Einzugsfläche»*

$$
r_s = 0.22 \cdot \sqrt{A_E}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $l_x$ | Spannweite in x | m | Vorgabe |
| $A_E$ | Einzugsfläche der Bodenplatte | m² | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
r_{sx} = 0.22 \cdot l_x = 0.22 \cdot 7\,\mathrm{m} = 1540\,\mathrm{mm}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
r_s = 0.22 \cdot \sqrt{A_E} = 0.22 \cdot \sqrt{16\,\mathrm{m}^{2}} = 0.88\,\mathrm{m}
$$

## Gebraucht von

- [[Breite des Stützstreifens]]
- [[Plattenrotation]]
- [[Rotation der Platte]]

## Im Code

- [[opencivil.durchstanzen.rotation#plattenrotation|plattenrotation]]
- [[opencivil.fundament.durchstanzen#DurchstanzenPlatte.ein_teil|DurchstanzenPlatte.ein_teil]]

## Themen

- [[Durchstanzen]]
- [[Durchstanzen der Bodenplatte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Wie stark sich die Platte über der Stütze verdreht, hängt davon ab, wie weit
das negative Moment reicht: bis zum Momentennullpunkt im Abstand $r_s$ von der
Stützenachse. In den Näherungsstufen 1 und 2 wird er aus der Spannweite
geschätzt, mit der grösseren der angrenzenden Spannweiten je Richtung
(4.3.6.4.4). In Stufe 3 kommt $r_s$ aus einer Berechnung nach der
Elastizitätstheorie und wird eingegeben; an Rand- und Eckstützen gilt ein
Mindestwert ([[Abstand zum Momentennullpunkt am Plattenrand]]).

Die Bodenplatte um die Vertiefung eines Fundaments hat keine Spannweite,
die man eingeben könnte ([[Durchstanzen der Bodenplatte]]). Das Werkzeug
denkt sich die Einzugsfläche $A_E$ der Stütze als quadratisches Feld und
nimmt dessen Seite als Spannweite: $r_s = 0.22\cdot\sqrt{A_E}$ – nach
Vorgabe, nicht nachgeschlagen.
