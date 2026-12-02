---
erzeugt: 548833830282
art: formel
tags: [formel]
normstelle: "Buch, Kap. 9.1.3"
---
> [!info] Normstelle
> Buch, Kap. 9.1.3

*In der Herleitung: «Schwedische Methode nach Fellenius»*

$$
F = \frac{1}{E - \Delta R_d} \sum \left[c \cdot \Delta l + \left((G + V) \cdot \cos\alpha - u \cdot \Delta l\right) \cdot \tan\varphi\right] \qquad \Delta l = \frac{\Delta x}{\cos\alpha}
$$

*In der Herleitung: «Schwedische Methode nach Fellenius»*

$$
F = \frac{1}{E - \Delta R_d} \sum \left[c \cdot \Delta l + \left((G + V) \cdot \cos\alpha - A \cdot \sin\alpha - u \cdot \Delta l\right) \cdot \tan\varphi\right] \qquad \Delta l = \frac{\Delta x}{\cos\alpha}
$$

## Im Code

- [[opencivil.boeschung.nachweis#_kreisansatz|_kreisansatz]]

## Themen

- [[Böschung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Schwedische Methode nach Fellenius lässt die Kräfte zwischen den
Lamellen weg: jede steht für sich auf ihrer Sohle, und ihre Normalkraft ist
der Teil ihrer Last senkrecht zur Sohle, weniger dem Porenwasserdruck auf
der Länge $\Delta l$. So folgt $F$ ohne Schritte. Meist liegt es etwas unter
$F$ nach Bishop ([[Sicherheit eines Gleitkreises nach Bishop]]).

Mit hohem Porenwasserdruck unterschätzt die Methode $F$ deutlich: der Druck
des Wassers zwischen den Lamellen fehlt ihr. An steilen Lamellen unter
Wasser kann die Normalkraft so negativ werden; dort zählt keine Reibung, nur
die Kohäsion, und die Herleitung nennt die Lamellen. Im Werkzeug steht sie
zum Vergleich neben Bishop.

$\Delta R_d$ ist, was Wände und Anker halten; es mindert, was treibt
([[Geländebruch, Grenzzustand Typ 3]]).

Im Erdbeben drückt die Ersatzkraft $A$ die Lamelle waagrecht; ihr Anteil
senkrecht zur Sohle ist $A \cdot \sin\alpha$. Wo die Sohle in der Richtung
der Bewegung abfällt, hebt er die Lamelle von ihr ab und mindert die
Normalkraft; am Fuss, wo die Sohle wieder ansteigt, drückt er sie an
([[Ersatzkraft einer Lamelle im Erdbeben]]).
