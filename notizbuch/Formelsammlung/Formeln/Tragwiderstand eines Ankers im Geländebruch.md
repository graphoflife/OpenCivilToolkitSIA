---
erzeugt: 49aff5faa31f
art: formel
tags: [formel]
normstelle: "SIA 267:2013, 10.5.2.2.3, Gl. (58) bis (60)"
---
> [!info] Normstelle
> SIA 267:2013, 10.5.2.2.3, Gl. (58) bis (60)

*In der Herleitung: «Was ein Anker hält, wenn das Tragwerk versagt, ehe er ganz gedehnt ist»*

$$
R_d = \gamma_A \cdot P_0 \le \frac{R_k}{\gamma_M}
$$

## Im Code

- [[opencivil.boeschung.nachweis#_haltansatz|_haltansatz]]

## Themen

- [[Böschung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein vorgespannter Anker ist mit der Festsetzkraft $P_0$ gespannt. Versagt
das Tragwerk, ehe er sich ganz dehnt – im Geländebruch der Regelfall –,
zählt nicht sein Tragwiderstand, sondern die Kraft, die dann in ihm steckt,
$\gamma_A \cdot P_0$ (SIA 267, 10.5.2.2.3). Der Ankerkraftbeiwert
$\gamma_A$ fasst, wie sich die Kraft bis dahin ändert, durch Relaxation,
Kriechen und Verschiebungen; in der Regel liegt er zwischen 0.8 und 1.1
(Gl. (59)). Mehr als $R_k / \gamma_M$ darf die Kraft nie sein (Gl. (60)),
mit $\gamma_M \ge 1.35$ (Gl. (57)); verletzt ein Anker das, sagt er es rot
und zählt mit $R_k / \gamma_M$.

Die Anker einer Reihe stehen im Abstand $s$; je Meter Böschung zählt
$R_d / s$. Ganz zählt die Kraft, wo die Gleitfläche den Anker vor seinem
Verankerungskörper kreuzt; kreuzt sie diesen, nimmt sie linear ab, bis
null an seinem Ende (10.5.4.2). Liegt der Anker ganz im Gleitkörper oder
sein Kopf nicht an ihm, hält er nichts.

Was er hält, ist, was seine Kraft $T$ am Kopf vom Treiben abzieht: beim
Kreis ihr Moment um den Mittelpunkt, durch $R$ geteilt; nach Janbu ihre
waagrechte Komponente, während die lotrechte die Lamelle unter dem Kopf
belastet und dort mit $\tan\alpha$ treibt. Die Reibung, die sie quer zur
Gleitfläche weckt, zählt nicht – nach Vorgabe, nicht nachgeschlagen. Das
Buch führt die lotrechte Komponente als Last der Lamelle, mit ihrer
Reibung (Kap. 14.4, Tabelle 14.26); ohne diese liegt das Werkzeug auf der
sicheren Seite.
