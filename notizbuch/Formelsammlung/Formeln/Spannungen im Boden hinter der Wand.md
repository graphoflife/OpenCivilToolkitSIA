---
erzeugt: d28b049f2bd7
art: formel
tags: [formel]
normstelle: "Kap. 9.3.12, 9.3.16"
---
> [!info] Normstelle
> Kap. 9.3.12, 9.3.16

*In der Herleitung: «Spannungen im Boden»*

$$
\sigma_v = \sum \gamma_i \cdot \Delta z_i, \quad u = \gamma_w \cdot (z - t_w), \quad \sigma'_v = \sigma_v - u
$$

## Im Code

- [[opencivil.erddruck.herleitung#_verlauf|_verlauf]]

## Themen

- [[Erddruck]]
- [[Stützmauer]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Was auf die Wand drückt, folgt aus der lotrechten Spannung im Boden. Sie
wächst mit dem Gewicht jeder Schicht darüber: über dem Grundwasser mit
$\gamma$, darunter mit dem gesättigten $\gamma_g$. Unter dem Spiegel
trägt das Porenwasser einen Teil, $u$, und der Erddruck rechnet mit dem
Rest, der wirksamen Spannung $\sigma'_v$ (Kap. 9.3.12, 9.3.16);
$\gamma_w$ ist die Raumlast des Wassers
([[Raumlast des Grundwassers]]). Die Schichten darüber wirken auf eine
tiefere wie eine Auflast, und an jeder Grenze springt der Erddruck mit
dem Beiwert der Schicht darunter.

Mit dem Spiegel 2 m unter dem Kopf, $\gamma = 20$ und $\gamma_g = 21$
kN/m³ ist in 4 m Tiefe $\sigma_v = 2 \cdot 20 + 2 \cdot 21 = 82$ kN/m²,
$u = 10 \cdot 2 = 20$ kN/m² und $\sigma'_v = 62$ kN/m². Das Wasser
drückt dafür selbst auf die Wand ([[Bemessungswert des Grundwasserdrucks]]).
In einer undrainierten Schicht steckt es in der totalen Spannung: dort
rechnet der Erddruck mit $\sigma_v$, und das Wasser drückt nicht für
sich (Kap. 9.3.6). Die Auflast kommt erst im Verlauf dazu
([[Aktiver Erddruck über die Tiefe]]).
