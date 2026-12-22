---
erzeugt: 8cc6514524a0
art: formel
tags: [formel]
normstelle: "SIA 267:2013, Figur 4"
---
> [!info] Normstelle
> SIA 267:2013, Figur 4

*In der Herleitung: «Wirksame Breite»*

$$
b' = b - 2 \cdot \left|e_b\right|
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b$ | Breite des Fundaments | m | Vorgabe |
| $e_b$ | Ausmitte der Last an der Sohle | m | [[Ausmitte an der Sohle]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
b' = b - 2 \cdot \left|e_b\right| = 3.1\,\mathrm{m} - 2 \cdot \left|0.121\,\mathrm{m}\right| = 2.86\,\mathrm{m}
$$

## Gebraucht von

- [[Gleitwiderstand]]
- [[Grundbruchwiderstand]]
- [[Lastneigungsfaktor i_c]]
- [[Lastneigungsfaktor i_q]]
- [[Lastneigungsfaktor i_γ]]

## Im Code

- [[opencivil.geotechnik.ausmitte#wirksam_schreiben|wirksam_schreiben]]

## Themen

- [[Grundbruch]]
- [[Gleiten]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Steht die Last ausmittig, rechnet der Grundbruch auf einem kleineren
Fundament, unter dem sie mittig steht (SIA 267:2013, Figur 4; Kap. 9.2.11):
je Richtung um die doppelte Ausmitte kürzer. Darauf gelten
[[Bruchspannung in der Sohle]] und Formfaktoren, und
$N_{Rd} = \sigma_f \cdot b' \cdot L'$. Ist $L - 2|e_L|$ kürzer als
$b - 2|e_b|$, ist es die Breite: $b'$ ist immer die kürzere Seite, wie
$b$ ohne Ausmitte. Im Tiefenfaktor und für den Gleitkörper bleibt das
ganze $b$ – das Buch sagt nicht, welches gilt; mit $b$ liegt es auf der
sicheren Seite (nach Vorgabe, nicht nachgeschlagen).
