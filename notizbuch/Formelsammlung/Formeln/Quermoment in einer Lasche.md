---
erzeugt: 8b87fe91a77b
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 6.1.1.10"
---
> [!info] Normstelle
> SIA 265:2012, 6.1.1.10

*In der Herleitung: «Die Kraft greift an der Fuge an: das biegt das Holz quer»*

$$
M_{q,Ed} = N_{Ed} \cdot \frac{b}{2}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $N_{Ed}$ | – | kN | Zwischenwert |
| $b$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
M_{q,Ed} = N_{Ed} \cdot \frac{b}{2} = 30\,\mathrm{kN} \cdot \frac{80\,\mathrm{mm}}{2} = 1.2\,\mathrm{kNm}
$$

## Gebraucht von

- [[Ausnützung, linear zusammengezählt]]

## Im Code

- [[opencivil.verbindungen.nachweise_holz#HolzImAnschluss._ausmitte|HolzImAnschluss._ausmitte]]

## Themen

- [[Holz im Anschluss]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Bolzen geben ihre Kraft an der Innenseite der Lasche ab, nicht in ihrer
Mitte. Diese Ausmitte von einer halben Dicke biegt die Lasche nach aussen.
