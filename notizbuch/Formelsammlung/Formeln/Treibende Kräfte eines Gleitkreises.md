---
erzeugt: c6eb28f119d9
art: formel
tags: [formel]
normstelle: "Buch, Kap. 9.1.3"
---
> [!info] Normstelle
> Buch, Kap. 9.1.3

*In der Herleitung: «Was den Gleitkörper längs der Gleitfläche treibt»*

$$
E = \sum (G + V) \cdot \sin\alpha + \sum H \cdot \frac{a}{R}
$$

*In der Herleitung: «Was den Gleitkörper längs der Gleitfläche treibt»*

$$
E = \sum (G + V) \cdot \sin\alpha + \sum A \cdot \frac{a_A}{R} + \sum H \cdot \frac{a}{R}
$$

## Im Code

- [[opencivil.boeschung.nachweis#_kreisansatz|_kreisansatz]]

## Themen

- [[Böschung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Gleitkörper ist der Boden zwischen dem Bogen des Kreises und dem
Gelände, in senkrechte Lamellen geschnitten. Jede trägt ihr Gewicht $G$ –
über dem Grundwasserspiegel mit $\gamma$, darunter gesättigt mit $\gamma_g$
– und was auf ihr lastet, $V$: das Wasser über dem Gelände und die Lasten,
die ständigen einfach, die veränderlichen mit $\gamma_Q$. Um den
Mittelpunkt dreht diese Last mit dem Hebel $R \cdot \sin\alpha$, wo $\alpha$
die Neigung ihrer Sohle ist; durch $R$ geteilt ist das die Kraft längs der
Gleitfläche. Lamellen jenseits des tiefsten Punkts haben ein negatives
$\alpha$ und halten den Körper zurück.

Steht an einem Ende des Körpers Wasser über dem Gelände, drückt es dort
waagrecht mit $H = \gamma_w \cdot h_w^2 / 2$, auf einem Drittel seiner Höhe;
sein Moment um den Mittelpunkt zählt, durch $R$ geteilt, ebenso. Wohin der
Körper rutscht, sagt das Vorzeichen des ganzen Moments: ein Hang, der nach
rechts steigt, rutscht nach links.

Im Erdbeben kommt das Moment der Ersatzkraft jeder Lamelle dazu,
$A \cdot a_A / R$ ([[Ersatzkraft einer Lamelle im Erdbeben]]).
