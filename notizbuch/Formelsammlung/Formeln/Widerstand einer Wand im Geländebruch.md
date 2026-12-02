---
erzeugt: 4dde5c34bde1
art: formel
tags: [formel]
normstelle: "SIA 267:2013, 5.3.5.8; Buch, Kap. 14.4"
---
> [!info] Normstelle
> SIA 267:2013, 5.3.5.8; Buch, Kap. 14.4

*In der Herleitung: «Was eine Wand hält: der kleinere Widerstand von Boden und Wand»*

$$
\Delta R_d = \min(S_d;\ V_{Rd})
$$

## Im Code

- [[opencivil.boeschung.nachweis#_haltansatz|_haltansatz]]

## Themen

- [[Böschung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Kreuzt eine Gleitfläche eine Wand, muss der Gleitkörper sie quer schieben,
um zu rutschen. Der Teil der Wand darunter wirkt wie ein Dübel (Huder, im
Buch Kap. 14.4): oben, an der Gleitfläche, frei drehbar, darunter auf den
Erdwiderstand gestützt ([[Erdwiderstand vor einer Wand im Geländebruch]]).
Wie viel er hält, $S_d$, sagt sein leichtester Bruch, gerechnet wie beim
quer belasteten Pfahl: ist er kurz, dreht er sich als Ganzes; ist er lang,
knickt er in einem Gelenk, wo das Moment $M_{Rd}$ erreicht. Mit langem
Fuss und gleichförmigem $p_d$ gibt das $S = \sqrt{2 \cdot p_d \cdot M_{Rd}}$,
die Formel des Buchs.

Wie beim Pfahldübel zählt der kleinere der Widerstände von Boden und
Bauteil (SIA 267, 5.3.5.8): höchstens die Querkraft $V_{Rd}$ der Wand. Von
Hand gibt man $\Delta R_d$ selbst ein. Beim Kreis zählt $S_d$ längs der
Gleitfläche, also ganz; nach Janbu waagrecht, wie das Buch den Dübel
einführt (Tabelle 14.26).
