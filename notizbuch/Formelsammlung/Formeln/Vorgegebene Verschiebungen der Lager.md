---
erzeugt: c5ce3e653cad
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Lager, die sich verschieben oder drehen»*

$$
\mathbf{F} = \mathbf{F}_L - \mathbf{K}_{fs} \cdot \mathbf{u}_s + \mathbf{k}_F \cdot \mathbf{u}_s \qquad \mathbf{d} = \mathbf{d}_x + \mathbf{d}_s
$$

## Im Code

- [[opencivil.stabwerk.herleitung#vorgegeben_ansatz|vorgegeben_ansatz]]

## Themen

- [[Steifigkeitsmethode]]
- [[Balkensystem analytisch]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein Lager, das sich um $u_s$ verschiebt oder dreht, hält seinen Knoten
nicht fest, sondern gibt ihm diese Verschiebung vor. Die Freiheitsgrade
zerfallen dann in freie ($f$) und vorgegebene ($s$), und die Zeilen der
freien lauten $\mathbf{K}_{ff} \cdot \mathbf{d}_f + \mathbf{K}_{fs} \cdot
\mathbf{u}_s = \mathbf{F}_L$. Die bekannte Verschiebung geht also als Last
$-\mathbf{K}_{fs} \cdot \mathbf{u}_s$ auf die rechte Seite; das
[[Gleichungssystem der Steifigkeitsmethode|Gleichungssystem]] bleibt
dasselbe. Gerechnet wird je Stab: seine Enden
verschieben sich um den vorgegebenen Teil $\mathbf{d}_s$ mehr, und seine
Stabendkräfte $\mathbf{k} \cdot (\mathbf{d}_x + \mathbf{d}_s) - \mathbf{f}$
enthalten ihn. Vorgegeben wird nur, was das Lager hält: der Teil von $u_s$
in seinen festen Richtungen; ein Gelenkende dreht sich nicht mit.

Hält das Lager mit einer Feder $k$, verschiebt sich deren Fusspunkt: die
Feder zieht mit $k \cdot (u - u_s)$. Ihr Anteil $k \cdot u$ steht schon in
der Steifigkeitsmatrix, der andere, $k \cdot u_s$, kommt als Last dazu.
Hält in der Richtung gar kein Lager, gibt es nichts vorzugeben, und die
Rechnung sagt es rot.

Zur Probe der beidseits eingespannte Balken, dessen eines Ende sich um
$\Delta$ setzt: die Lager nehmen $12\,EI\,\Delta/L^3$ und
$6\,EI\,\Delta/L^2$ auf; dreht sich das Ende um $\theta$, sind es
$4\,EI\,\theta/L$ dort und $2\,EI\,\theta/L$ am anderen Ende.
