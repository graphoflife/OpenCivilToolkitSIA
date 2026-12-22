---
erzeugt: 45f82b9be6de
art: formel
tags: [formel]
normstelle: "SIA 261:2020, 4.3.2.4, Gl. (5)"
---
> [!info] Normstelle
> SIA 261:2020, 4.3.2.4, Gl. (5)

*In der Herleitung: «Ruhedruckbeiwert für normal konsolidierten Boden»*

$$
K_0 = \frac{(1 - \sin\varphi'_k) \cdot (1 + \sin\beta)}{\cos\beta}
$$

## Im Code

- [[opencivil.erddruck.herleitung#_beiwerte|_beiwerte]]

## Themen

- [[Erddruck]]
- [[Stützmauer]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Bewegt sich die Wand nicht, bleibt der Boden dahinter, wie er lag, und
drückt mit dem Ruhedruck – mehr als aktiv, weil sich keine Gleitfläche
bildet, die ihn entlastet. Für normal konsolidierten Boden ist
$K_0 = 1 - \sin\varphi'_k$, mit $\varphi'_k = 30^\circ$ also 0.5; unter
einem Gelände, das von der Wand weg ansteigt, wächst er mit
$(1 + \sin\beta)/\cos\beta$, mit $\beta = 20^\circ$ auf 0.714
(SIA 261:2020, 4.3.2.4, Gl. (5)). Die Formel gilt nur bis
$\beta = \varphi'_k$; steiler sagt die Wand bei der Schicht, warum.

Der Ruhedruck wirkt parallel zum Gelände (SIA 261:2020, 4.3.2.4): an
einer rauen Wand ist $\delta = \beta$ (SIA 267:2013, Gl. (75)), an einer
glatten null. An einer geneigten Wand rechnet das Werkzeug mit demselben
$K_0$ wie an einer lotrechten – nach Vorgabe, nicht nachgeschlagen. Wird
hinter der Wand verdichtet, kann der Druck über dem Ruhedruck liegen
(SIA 261:2020, 4.3.1.6); das rechnet das Werkzeug nicht.
