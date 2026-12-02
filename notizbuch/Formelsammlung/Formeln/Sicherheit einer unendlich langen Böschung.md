---
erzeugt: 5cd816a5efcb
art: formel
tags: [formel]
normstelle: "Buch, Kap. 9.1.8 und 9.1.9"
---
> [!info] Normstelle
> Buch, Kap. 9.1.8 und 9.1.9

*In der Herleitung: «Sicherheit der unendlich langen Böschung»*

$$
F = \frac{c \cdot \Delta l + \left(G \cdot \cos\alpha - U\right) \cdot \tan\varphi}{G \cdot \sin\alpha}
$$

*In der Herleitung: «Sicherheit der unendlich langen Böschung»*

$$
F = \frac{c \cdot \Delta l + \left(G \cdot \cos\alpha - A \cdot \sin\alpha - U\right) \cdot \tan\varphi}{G \cdot \sin\alpha + A \cdot \cos\alpha}
$$

## Im Code

- [[opencivil.boeschung.unendlich#ansatz|ansatz]]

## Themen

- [[Böschung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

An der Lamelle ([[Lamelle einer unendlich langen Böschung]]) treibt längs
der Gleitfläche, was von Gewicht und Ersatzkraft in ihre Richtung fällt,
$T = G \cdot \sin\alpha + A \cdot \cos\alpha$. Quer drückt sie mit
$N = G \cdot \cos\alpha - A \cdot \sin\alpha - U$ auf die Gleitfläche, und
die hält $R = c \cdot \Delta l + N \cdot \tan\varphi$. $F = R / T$ sagt,
durch wie viel sich die Festigkeit noch teilen liesse, bis die Lamelle
rutscht.

Ohne Wasser, Kohäsion und Erdbeben bleibt $F = \tan\varphi / \tan\alpha$:
der Hang hält, solange er flacher ist als der Reibungswinkel, wie tief die
Gleitfläche auch liegt – bei $\alpha = 20°$ und $\varphi' = 30°$ sind das
1.59. Strömt das Wasser bis zur Oberfläche, mindert sein Druck die
Reibung, aber nicht, was treibt: $F = \gamma' / \gamma_g \cdot \tan\varphi
/ \tan\alpha$, mit $\gamma_g = 21$ kN/m³ und $\gamma_w = 10$ kN/m³ also
0.83, gut die Hälfte – so steht der Hang aus Kap. 9.1.8 des Buchs im
Prüfprojekt. Mit Kohäsion kommt
$c / (\gamma \cdot t \cdot \sin\alpha \cdot \cos\alpha)$ dazu: sie zählt
umso mehr, je weniger tief die Gleitfläche liegt. Undrainiert hält nur
$s_u \cdot \Delta l$.

Mit den Bemessungswerten der Festigkeit ist $R_d = F \cdot E_d / \gamma_R$
([[Geländebruch, Grenzzustand Typ 3]]): nachgewiesen ist
$F / \gamma_R \geq 1$, wie für einen Gleitkörper der gezeichneten
Böschung. Hebt das Erdbeben an einem steilen Hang die Lamelle stärker, als
sie auf die Gleitfläche drückt, zählt keine Reibung, $N$ bleibt null –
nach Vorgabe, nicht nachgeschlagen, wie in der gezeichneten Böschung.
