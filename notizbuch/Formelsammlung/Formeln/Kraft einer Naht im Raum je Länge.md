---
erzeugt: bc4b4d00ad01
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 6.3.2.2, (87)"
---
> [!info] Normstelle
> SIA 263:2013, 6.3.2.2, (87)

*In der Herleitung: «Zusammen, unabhängig von der Richtung»*

$$
q_{Ed} = \sqrt{\left(q_x\right)^{2} + \left(q_y\right)^{2} + \left(q_z\right)^{2}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $q_x$ | – | N/mm | Zwischenwert |
| $q_y$ | – | N/mm | Zwischenwert |
| $q_z$ | – | N/mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  q_{Ed} &= \sqrt{\left(q_x\right)^{2} + \left(q_y\right)^{2} + \left(q_z\right)^{2}} \\
  &= \sqrt{\left(214.7\,\mathrm{N}/\mathrm{mm}\right)^{2} + \left(-23.2\,\mathrm{N}/\mathrm{mm}\right)^{2} + \left(128.4\,\mathrm{N}/\mathrm{mm}\right)^{2}} \\
  &= 251.2\,\mathrm{N}/\mathrm{mm}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_frei#Freienaht|Freienaht._schreiben]]

## Themen

- [[Kehlnähte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Eine Kehlnaht reisst in ihrer Kehle, und dort zählt nach der Norm nur, wie gross
die Kraft ist, nicht wohin sie zeigt. Die drei Anteile an einer Stelle geben
darum zusammen einfach die Länge des Vektors.
