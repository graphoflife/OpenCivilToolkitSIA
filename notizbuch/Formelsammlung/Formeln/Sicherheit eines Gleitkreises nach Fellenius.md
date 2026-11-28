---
erzeugt: e823f157e0dc
art: formel
tags: [formel]
normstelle: "Buch, Kap. 9.1.3"
---
> [!info] Normstelle
> Buch, Kap. 9.1.3

*In der Herleitung: «Schwedische Methode nach Fellenius»*

$$
F = \frac{1}{E} \sum \left[c \cdot \Delta l + \left((G + V) \cdot \cos\alpha - u \cdot \Delta l\right) \cdot \tan\varphi\right] \qquad \Delta l = \frac{\Delta x}{\cos\alpha}
$$

## Im Code

- [[opencivil.boeschung.nachweis#Gelaendebruch.ansatz|Gelaendebruch.ansatz]]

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
