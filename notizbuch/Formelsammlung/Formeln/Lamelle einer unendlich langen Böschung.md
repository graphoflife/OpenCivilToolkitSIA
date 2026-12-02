---
erzeugt: e2a7476bdd22
art: formel
tags: [formel]
normstelle: ["Buch, Kap. 9.1.8", "Buch, Kap. 9.1.8; SIA 267:2013, 7.5.2.1, Gl. (23); 7.5.2.2"]
---
> [!info] Normstellen
> Buch, Kap. 9.1.8 · Buch, Kap. 9.1.8; SIA 267:2013, 7.5.2.1, Gl. (23); 7.5.2.2

*In der Herleitung: «Eine Lamelle der unendlich langen Böschung»*

$$
G = (z_1 \cdot \gamma + z_2 \cdot \gamma_g) \cdot \Delta x \qquad U = z_2 \cdot \gamma_w \cdot \Delta x \cdot \cos\alpha \qquad \Delta l = \frac{\Delta x}{\cos\alpha}
$$

*In der Herleitung: «Eine Lamelle der unendlich langen Böschung»*

$$
G = (z_1 \cdot \gamma + z_2 \cdot \gamma_g) \cdot \Delta x \qquad U = z_2 \cdot \gamma_w \cdot \Delta x \cdot \cos\alpha \qquad A = k_h \cdot G \qquad \Delta l = \frac{\Delta x}{\cos\alpha}
$$

## Im Code

- [[opencivil.boeschung.unendlich#ansatz|ansatz]]

## Themen

- [[Böschung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Setzt sich ein Hang nach beiden Seiten ohne Ende gleich fort, sieht jede
Lamelle aus wie die nächste: was ihre Nachbarn links und rechts auf sie
drücken, ist gleich gross und hebt sich auf. Es genügt darum eine Lamelle,
$\Delta x = 1$ m breit, mit ihrem Gewicht, dem Druck des Wassers auf ihre
Sohle und im Erdbeben ihrer Ersatzkraft.

$z_1$ und $z_2$ sind lotrecht gemessen, wie die Tiefen $t$ der Gleitfläche
und $t_w$ des Grundwasserspiegels: über dem Spiegel wiegt der Boden
$\gamma$, darunter gesättigt $\gamma_g$. Strömt das Wasser parallel zum
Hang, stehen die Linien gleichen Potentials senkrecht auf ihm; an der Sohle
herrscht darum der Porenwasserdruck $z_2 \cdot \gamma_w \cdot \cos^2\alpha$,
und über ihre Länge $\Delta l$ gibt das $U$. Undrainiert rechnet die
Lamelle mit totalen Spannungen: das Wasser wiegt mit, drückt aber nicht,
$U = 0$.

Im Erdbeben trägt die Lamelle waagrecht $A = k_h \cdot G$, hangabwärts
([[Erdbebenbeiwert einer Böschung]]). Was daraus folgt, sagt
[[Sicherheit einer unendlich langen Böschung]].
