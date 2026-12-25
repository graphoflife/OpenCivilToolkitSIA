---
erzeugt: d8de88dcf4f2
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 6.5.3.7, (106)"
---
> [!info] Normstelle
> SIA 265:2012, 6.5.3.7, (106)

*In der Herleitung: «Ausziehfestigkeit rechtwinklig zur Faser»*

$$
f_{ax,k} = 0.52 \cdot \left(d\right)^{-0.5} \cdot \left(l_1\right)^{-0.1} \cdot \left(\rho_k\right)^{0.8} \cdot \min\left(\frac{d}{8};\ 1\right) \quad \left(d\ \text{in}\ \mathrm{mm},\ l_1\ \text{in}\ \mathrm{mm},\ \rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $d$ | Nenndurchmesser der Schrauben | mm | Vorgabe |
| $l_1$ | Gewinde im Nebenträger, längs der Schraube | mm | Vorgabe |
| $\rho_k$ | Rohdichte, 5%-Fraktil | kg/m³ | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  f_{ax,k} &= 0.52 \cdot \left(d\right)^{-0.5} \cdot \left(l_1\right)^{-0.1} \cdot \left(\rho_k\right)^{0.8} \cdot \min\left(\frac{d}{8};\ 1\right) \\
  &= 0.52 \cdot \left(8\right)^{-0.5} \cdot \left(120\right)^{-0.1} \cdot \left(380\right)^{0.8} \cdot \min\left(\frac{8}{8};\ 1\right) \\
  &= 13.2\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{in}\ \mathrm{mm},\ l_1\ \text{in}\ \mathrm{mm},\ \rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

## Gebraucht von

- [[Scherfestigkeit am Gewinde einer Holzschraube]]

## Im Code

- [[opencivil.verbindungen.nachweise_vollgewinde#Gewindetrag|Gewindetrag._widerstand]]

## Themen

- [[Gewinde im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Wie gut das Holz ein Gewinde rechtwinklig zur Faser hält, je Fläche des
Gewindemantels. Schwereres Holz hält besser. Dickere Schrauben und längere
Gewinde halten je Fläche etwas weniger, weil sich die Kraft ungleich verteilt.

Die Formel gilt für Durchmesser von 6 bis 12 mm und einen Kern von 0.6 bis 0.75
davon. Für andere Schrauben steht der Wert in der Zulassung.
