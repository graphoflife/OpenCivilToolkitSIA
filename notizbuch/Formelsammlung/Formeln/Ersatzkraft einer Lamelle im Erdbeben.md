---
erzeugt: 3ba241f0a59a
art: formel
tags: [formel]
normstelle: "SIA 267:2013, 7.5.2.1, Gl. (23); 7.5.2.2"
---
> [!info] Normstelle
> SIA 267:2013, 7.5.2.1, Gl. (23); 7.5.2.2

*In der Herleitung: «Waagrechte Ersatzkraft einer Lamelle im Erdbeben»*

$$
A = k_h \cdot G + k_h \cdot V_A
$$

## Im Code

- [[opencivil.boeschung.nachweis#_bebenansatz|_bebenansatz]]

## Themen

- [[Böschung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Ersatzkraft greift an jeder Lamelle waagrecht an, in der Richtung, in
die der Gleitkörper rutscht. Am Boden ist sie $k_h \cdot G$, im Schwerpunkt
seines Gewichts; unter dem Grundwasser zählt er gesättigt, denn in einem
dichten Boden schwingt das Porenwasser mit dem Korngerüst (SIA 267:2013,
7.5.2.8, unterhalb $k = 5 \cdot 10^{-4}$ m/s). An den Lasten auf der Lamelle
ist sie $k_h \cdot V_A$, am Gelände; $V_A$ zählt die ständigen Lasten ganz
und die veränderlichen mit $\psi_2$, wie in der Bemessungssituation
Erdbeben (SIA 260:2013, 4.4.3.5, Gl. (17)). Das Wasser über dem Gelände
gehört nicht zu $V_A$: es schwingt nicht mit dem Boden, und seinen
dynamischen Druck rechnet das Werkzeug nicht – nach Vorgabe, nicht
nachgeschlagen.

Am Kreis treibt $A$ mit ihrem Moment um den Mittelpunkt, $A \cdot a_A / R$,
wo $a_A$ der lotrechte Abstand zwischen Mittelpunkt und Angriffspunkt ist
([[Treibende Kräfte eines Gleitkreises]]); nach Janbu treibt sie mit ganzem
$A$ ([[Treibende Kräfte eines Gleitpolygons]]). Bishop und Janbu halten
jede Lamelle lotrecht im Gleichgewicht: dort ändert $A$ den Widerstand nur
über das kleinere $F$. Nach Fellenius zählt $A$ auch quer zur Gleitfläche
([[Sicherheit eines Gleitkreises nach Fellenius]]).

Der Widerstand zählt im Erdbeben wie sonst, mit denselben Partialfaktoren
und demselben $\gamma_R$ (SIA 267:2013, 7.5.3.1). Das Werkzeug rechnet
jeden Gleitkörper darum in zwei Situationen, ohne und im Erdbeben – im
Erdbeben die veränderlichen Lasten $\psi_2$-fach und, wo es welche gibt,
auch ohne sie –, und das kleinste $F$ zählt.
