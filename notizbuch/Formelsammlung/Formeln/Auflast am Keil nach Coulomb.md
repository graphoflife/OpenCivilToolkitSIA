---
erzeugt: 3bf7756c4aa2
art: formel
tags: [formel]
normstelle: "Kap. 14.5"
---
> [!info] Normstelle
> Kap. 14.5

$$
f_q = \frac{1}{1 - \tan\alpha \cdot \tan\beta}
$$

## Im Code

- [[opencivil.erddruck.herleitung#_beiwerte|_beiwerte]]

## Themen

- [[Erddruck]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Eine Auflast $q$ gilt je Quadratmeter Grundriss. Auf dem Keil nach
Coulomb liegt sie auf seiner ganzen Breite $d$, und sein Gewicht wächst
mit derselben Breite:
$G = \tfrac12 \cdot \gamma \cdot H \cdot d \cdot (1 - \tan\alpha \cdot \tan\beta)$
([[Keil mit ebener Gleitfläche]]). Die Auflast wirkt darum wie ein
schwererer Boden auf derselben Gleitfläche, und aus dem Gleichgewicht
des Keils (Kap. 14.5) drückt sie mit $f_q \cdot K \cdot q$ – nach
Vorgabe, nicht nachgeschlagen.

Ist $\alpha$ oder $\beta$ null, ist $f_q = 1$, wie in Kap. 9.3.10, und
die Auflast drückt mit $K \cdot q$. Haben $\alpha$ und $\beta$ dasselbe
Vorzeichen, ist er grösser: mit $\alpha = 10^\circ$ und
$\beta = 20^\circ$ ist $f_q = 1.069$. Beim Ruhedruck gibt es keinen
Keil; dort zählt $q$ ohne $f_q$.
