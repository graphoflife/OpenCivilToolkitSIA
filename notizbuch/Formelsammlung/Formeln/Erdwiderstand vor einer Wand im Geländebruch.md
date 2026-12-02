---
erzeugt: 7510a7a6df50
art: formel
tags: [formel]
normstelle: "SIA 267:2013, 5.3.5.5 bis 5.3.5.7, Gl. (13), (14)"
---
> [!info] Normstelle
> SIA 267:2013, 5.3.5.5 bis 5.3.5.7, Gl. (13), (14)

*In der Herleitung: «Erdwiderstand vor einer Wand unter der Gleitfläche, je Meter»*

$$
p_d = \eta \cdot \frac{e_p - \max(0;\ e_a)}{\gamma_M}
$$

## Im Code

- [[opencivil.boeschung.nachweis#_haltansatz|_haltansatz]]

## Themen

- [[Böschung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Unter der Gleitfläche steckt die Wand im Boden, der ruht. Schiebt der
Gleitkörper sie quer, stützt sie sich dort auf den Boden auf der Seite,
auf die er rutscht – an einer Baugrube auf den Boden unter der Sohle. Er
hält mit dem Erdwiderstand $e_p$; von der anderen Seite drückt der aktive
Erddruck $e_a$, soweit er positiv ist. Beide nach Rankine, ohne
Wandreibung, die Tiefe lotrecht ab dem Gelände auf dieser Seite – nach
Vorgabe, nicht nachgeschlagen. Drainiert zählt die wirksame Spannung mit
$\varphi'_k$ und $c'_k$, undrainiert die totale mit $s_{u,k}$.

Der Erdwiderstand ist ein Widerstand des Baugrunds: sein Bemessungswert ist
der charakteristische mal $\eta = 1.0$, geteilt durch $\gamma_M = 1.4$
(SIA 267, 5.3.5.5 bis 5.3.5.7, Gl. (13), (14)). So rechnet auch der quer
belastete Pfahl ([[Bemessungswert des Erdwiderstands am Pfahl]]), hier je
Meter Wand.
