---
erzeugt: fe56c282b1a5
art: formel
tags: [formel]
normstelle: "Kap. 9.3.13"
---
> [!info] Normstelle
> Kap. 9.3.13

*In der Herleitung: «Erdwiderstand nach Coulomb»*

$$
K_p = \frac{\cos^2(\varphi' - \alpha)}{\cos^2\alpha \cdot \cos(\delta - \alpha) \cdot \left[1 - \sqrt{\dfrac{\sin(\varphi' - \delta) \cdot \sin(\varphi' + \beta)}{\cos(\delta - \alpha) \cdot \cos(\alpha + \beta)}}\right]^2}
$$

## Im Code

- [[opencivil.erddruck.herleitung#_beiwerte|_beiwerte]]

## Themen

- [[Erddruck]]
- [[Stützmauer]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Wird die Wand gegen den Boden geschoben, hält er dagegen, bis ein Keil
nach oben ausweicht: der Erdwiderstand ist der grösste Druck, den der
Boden so aufnimmt. Coulomb prüft wieder Keile mit ebener Gleitfläche;
der Boden weicht auf der aus, die am wenigsten Widerstand bietet
([[Erdwiderstand des Keils]]), und die Formel gibt diesen kleinsten Wert
geschlossen an (Kap. 9.3.13). Ohne Neigungen und Wandreibung bleibt
Rankine, $K_p = \tan^2(45^\circ + \varphi'/2)$, mit
$\varphi' = 30^\circ$ genau 3.

An einer rauen Wand steigt der Boden beim Ausweichen an ihr auf,
$\delta$ ist negativ: $\delta = -\varphi'_k/2$ (SIA 267:2013, Gl. (76)),
und mit $\varphi'_k = 30^\circ$ wird $K_p = 4.98$. Die ebene Gleitfläche
gibt mehr als die wirkliche, gekrümmte; bis $|\delta| \le \varphi'/2$
bleibt der Unterschied klein (Kap. 9.3.8, 10.3) – darum nicht mehr
Wandreibung als die Hälfte. An einer rauen, lotrechten Wand unter
waagrechtem Gelände vergleicht die Herleitung mit Caquot-Kérisel
(Kap. 10.3, Tabelle 10.6): mit $\varphi'_k = 30^\circ$ und
$\delta = -15^\circ$ gibt Coulomb $K_{ph} = 4.81$ statt 4.63, knapp 4 %
mehr.
