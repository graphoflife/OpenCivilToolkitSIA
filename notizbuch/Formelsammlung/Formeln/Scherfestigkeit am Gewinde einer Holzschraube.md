---
erzeugt: 13fdc8032754
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 6.5.3.6, (104)"
---
> [!info] Normstelle
> SIA 265:2012, 6.5.3.6, (104)

*In der Herleitung: «Scherfestigkeit am Gewinde, unter diesem Winkel»*

$$
f_{v,\alpha,d} = \frac{0.62 \cdot f_{ax,k}}{\pi \cdot \left(\sin^{2} \alpha_F + 1.2 \cdot \cos^{2} \alpha_F\right)}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_{ax,k}$ | – | N/mm² | [[Ausziehfestigkeit einer Holzschraube]] |
| $\alpha_F$ | – | ° | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  f_{v,\alpha,d} &= \frac{0.62 \cdot f_{ax,k}}{\pi \cdot \left(\sin^{2} \alpha_F + 1.2 \cdot \cos^{2} \alpha_F\right)} \\
  &= \frac{0.62 \cdot 13.2\,\mathrm{N}/\mathrm{mm}^{2}}{\pi \cdot \left(\sin^{2} 45{}^{\circ} + 1.2 \cdot \cos^{2} 45{}^{\circ}\right)} \\
  &= 2.37\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

## Gebraucht von

- [[Ausziehwiderstand einer Schraube in der Gruppe]]

## Im Code

- [[opencivil.verbindungen.nachweise_vollgewinde#Gewindetrag|Gewindetrag._widerstand]]

## Themen

- [[Gewinde im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Dieselbe Festigkeit, auf den Mantel des Gewindes umgerechnet und für eine
Schraube, die schräg zur Faser steht. Bei 90° ist sie am grössten. Entlang der
Faser hält das Holz weniger.
