---
erzeugt: fcd84df52e77
art: formel
tags: [formel]
normstelle: "SIA 260:2013, Tabelle 2"
---
> [!info] Normstelle
> SIA 260:2013, Tabelle 2

*In der Herleitung: «Reduktionsbeiwert, selten»*

$$
\psi_0 = \max\left(1 - \frac{60}{h_0};\ 0\right) \quad \left(h_0\ \text{in}\ \mathrm{m}\right)
$$

*In der Herleitung: «Reduktionsbeiwert, häufig»*

$$
\psi_1 = \max\left(1 - \frac{250}{h_0};\ 0\right) \quad \left(h_0\ \text{in}\ \mathrm{m}\right)
$$

*In der Herleitung: «Reduktionsbeiwert, quasi-ständig»*

$$
\psi_2 = \max\left(1 - \frac{1000}{h_0};\ 0\right) \quad \left(h_0\ \text{in}\ \mathrm{m}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $h_0$ | Bezugshöhe | m | [[Bezugshöhe der Schneelast]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\psi_0 = \max\left(1 - \frac{60}{h_0};\ 0\right) = \max\left(1 - \frac{60}{600};\ 0\right) = 0.9 \quad \left(h_0\ \text{in}\ \mathrm{m}\right)
$$

Mit den Zahlen aus dem Beispielprojekt:

$$
\psi_1 = \max\left(1 - \frac{250}{h_0};\ 0\right) = \max\left(1 - \frac{250}{600};\ 0\right) = 0.58 \quad \left(h_0\ \text{in}\ \mathrm{m}\right)
$$

Mit den Zahlen aus dem Beispielprojekt:

$$
\psi_2 = \max\left(1 - \frac{1000}{h_0};\ 0\right) = \max\left(1 - \frac{1000}{600};\ 0\right) = 0 \quad \left(h_0\ \text{in}\ \mathrm{m}\right)
$$

## Im Code

- [[opencivil.einwirkungen.herleitung#_psi|_psi]]

## Themen

- [[Schnee und Wind]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Eine Schneelast mit ihrem vollen Wert tritt selten zusammen mit dem vollen
Wind auf. Die $\psi$ sagen, wie viel davon in einer Kombination zählt (SIA
260:2013, Tabelle 2): $\psi_0$ als Begleiteinwirkung und für den seltenen
Wert, $\psi_1$ für den häufigen, $\psi_2$ für den quasi-ständigen.

Je höher der Ort, desto länger bleibt der Schnee liegen, desto grösser
werden sie: bei $h_0$ = 1000 m sind es 0.94, 0.75 und 0, bei 1250 m 0.95,
0.80 und 0.20. $h_0$ ist die Höhe mit dem Zuschlag der Karte
([[Bezugshöhe der Schneelast]]). Unter null fällt keiner.
