---
erzeugt: 044a07716f89
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 5.2.3.2"
---
> [!info] Normstelle
> SIA 262:2025, 5.2.3.2

*In der Herleitung: «Kleinster lichter Abstand – 1. Lage»*

$$
a_{min,1,y} = \max\left(D_{max};\ \varnothing_{1,y,g};\ 20\ \mathrm{mm}\right)
$$

*In der Herleitung: «Kleinster lichter Abstand – 2. Lage»*

$$
a_{min,2,x} = \max\left(D_{max};\ \varnothing_{2,x,g};\ \varnothing_{2,x,z};\ 20\ \mathrm{mm}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $D_{max}$ | Grösstkorndurchmesser | mm | Vorgabe |
| $\varnothing_{1,y,g}$ | Stabdurchmesser 1. Lage Grundbewehrung | mm | Vorgabe |
| $\varnothing_{2,x,g}$ | Stabdurchmesser 2. Lage Grundbewehrung | mm | Vorgabe |
| $\varnothing_{2,x,z}$ | Stabdurchmesser 2. Lage Zulage | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  a_{min,1,y} &= \max\left(D_{max};\ \varnothing_{1,y,g};\ 20\ \mathrm{mm}\right) \\
  &= \max\left(32\,\mathrm{mm};\ 12\,\mathrm{mm};\ 20\ \mathrm{mm}\right) \\
  &= 32\,\mathrm{mm} \quad \le \quad a_{1,y} = 138\,\mathrm{mm}
\end{aligned}
$$

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  a_{min,2,x} &= \max\left(D_{max};\ \varnothing_{2,x,g};\ \varnothing_{2,x,z};\ 20\ \mathrm{mm}\right) \\
  &= \max\left(32\,\mathrm{mm};\ 18\,\mathrm{mm};\ 12\,\mathrm{mm};\ 20\ \mathrm{mm}\right) \\
  &= 32\,\mathrm{mm} \quad \le \quad a_{2,x} = 60\,\mathrm{mm}
\end{aligned}
$$

## Im Code

- [[opencivil.nachweis.konstruktive_regeln#KonstruktiveRegeln._abstand|KonstruktiveRegeln._abstand]]

## Themen

- [[Konstruktive Regeln]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Zwischen zwei Stäben muss der Beton durchfliessen und sich verdichten
lassen, und um jeden Stab braucht er Raum für den Verbund. Darum verlangt
SIA 262, 5.2.3.2, einen lichten Abstand von wenigstens dem Grösstkorn,
dem Stabdurchmesser und 20 mm – das Grösste der drei. Mit Zulage zählt der
dickere der beiden Stäbe.

Das Grösstkorn $D_{max}$ steht im Fenster der Platte; es geht auch in
$k_g$ der Querkraft ohne Bügel ein. Die Regel gilt in jeder Lage, auch in
y. Die Bewehrungssuche nimmt in x keinen Durchmesser, nach dem der lichte
Abstand zu klein wird, und sagt es, wenn sie darum nichts findet.
