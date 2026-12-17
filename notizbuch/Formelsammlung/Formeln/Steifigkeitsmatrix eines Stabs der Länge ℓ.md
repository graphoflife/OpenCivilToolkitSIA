---
erzeugt: afe668cf06a8
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Steifigkeitsmatrix eines Stabs der Länge ℓ, in seinen Achsen»*

$$
\mathbf{k} = \begin{bmatrix} \frac{EA_i}{\ell} & 0 & 0 & -\frac{EA_i}{\ell} & 0 & 0 \\ 0 & \frac{12EI_i}{\ell^3} & \frac{6EI_i}{\ell^2} & 0 & -\frac{12EI_i}{\ell^3} & \frac{6EI_i}{\ell^2} \\ 0 & \frac{6EI_i}{\ell^2} & \frac{4EI_i}{\ell} & 0 & -\frac{6EI_i}{\ell^2} & \frac{2EI_i}{\ell} \\ -\frac{EA_i}{\ell} & 0 & 0 & \frac{EA_i}{\ell} & 0 & 0 \\ 0 & -\frac{12EI_i}{\ell^3} & -\frac{6EI_i}{\ell^2} & 0 & \frac{12EI_i}{\ell^3} & -\frac{6EI_i}{\ell^2} \\ 0 & \frac{6EI_i}{\ell^2} & \frac{2EI_i}{\ell} & 0 & -\frac{6EI_i}{\ell^2} & \frac{4EI_i}{\ell} \end{bmatrix}
$$

## Im Code

- [[opencivil.analytisch.herleitung|_ansaetze]]

## Themen

- [[Balkensystem analytisch]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Dieselbe Matrix wie die [[Steifigkeitsmatrix eines Stabs]] mit Zahlen, nur
genau: $EA_i$ und $EI_i$ sind die Vielfachen von $EA$ und $EI$, die der Stab
$i$ trägt, und $\ell$ ist seine Länge als Vielfaches von $L$ – unter 45°
etwa $\sqrt{2}\,L$, darum rechnet die Algebra auch mit Wurzeln.

Die Einträge folgen aus der Biegelinie unter einer Einheitsverschiebung je
Freiheitsgrad, die Enden sonst festgehalten: längs $EA/\ell$, quer
$12\,EI/\ell^3$, die Drehung am selben Ende $4\,EI/\ell$, am anderen
$2\,EI/\ell$, und die Kopplung von Querverschiebung und Drehung
$6\,EI/\ell^2$. Ist ein Ende gelenkig, hat es eine eigene Drehung, und das
Moment dort bleibt null.
