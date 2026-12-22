---
erzeugt: 174130bba203
art: formel
tags: [formel]
normstelle: "SIA 261:2020, 4.3.2.5, Gl. (6), (7)"
---
> [!info] Normstelle
> SIA 261:2020, 4.3.2.5, Gl. (6), (7)

*In der Herleitung: «Erdwiderstand»*

$$
e_{ph} = K_{ph} \cdot (\sigma'_v + f_q \cdot q) + 2 \cdot c'_k \cdot \sqrt{K_{ph}}, \quad e_{pv} = e_{ph} \cdot \tan(\delta - \alpha)
$$

## Im Code

- [[opencivil.erddruck.herleitung#_verlauf|_verlauf]]

## Themen

- [[Erddruck]]
- [[Stützmauer]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Je Tiefe der grösste Druck, den der Boden aufnimmt: der Beiwert mal die
wirksame Spannung samt Auflast, und die Kohäsion trägt mit
$2 \cdot c'_k \cdot \sqrt{K_{ph}}$ dazu bei (SIA 261:2020, 4.3.2.5,
Gl. (6), (7)). Eine Zugzone gibt es hier nicht: die Kohäsion hilft schon
am Kopf. Der lotrechte Teil ist an einer rauen Wand negativ – der Boden
schiebt die Wand nach oben.

Mit $\varphi'_k = 30^\circ$ an einer rauen Wand ist $K_{ph} = 4.81$: in
1 m Tiefe, mit $\gamma = 20$ kN/m³ und ohne Kohäsion, nimmt der Boden
$4.81 \cdot 20 = 96$ kN/m² auf – gut siebzehnmal, was der aktive
Erddruck dort drückt. Wie viel davon zählt, sagt
[[Bemessungswert des Erdwiderstands]]; die veränderliche Auflast zählt
dort nicht.
