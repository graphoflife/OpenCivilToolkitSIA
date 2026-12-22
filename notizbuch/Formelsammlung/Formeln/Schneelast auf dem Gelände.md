---
erzeugt: cff2ca59ff92
art: formel
tags: [formel]
normstelle: "SIA 261:2020, 5.2.6, Gl. (10)"
---
> [!info] Normstelle
> SIA 261:2020, 5.2.6, Gl. (10)

*In der Herleitung: «Schneelast auf waagrechtem Gelände»*

$$
s_k = \max\left\{\left[1 + \left(\frac{h_0}{350}\right)^2\right] \cdot 0.4;\ 0.9\right\} \quad \left(h_0\ \text{in}\ \mathrm{m}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $h_0$ | Bezugshöhe | m | [[Bezugshöhe der Schneelast]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  s_k &= \max\left\{\left[1 + \left(\frac{h_0}{350}\right)^2\right] \cdot 0.4;\ 0.9\right\} \\
  &= \max\left\{\left[1 + \left(\frac{600}{350}\right)^2\right] \cdot 0.4;\ 0.9\right\} \\
  &= 1.58\,\mathrm{kN}/\mathrm{m}^{2} \quad \left(h_0\ \text{in}\ \mathrm{m}\right)
\end{aligned}
$$

## Gebraucht von

- [[Schneelast auf dem Dach]]

## Im Code

- [[opencivil.einwirkungen.herleitung#_gelaende|_gelaende]]

## Themen

- [[Schnee und Wind]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

$s_k$ ist die charakteristische Schneelast auf waagrechtem Gelände, in
kN/m². Sie wächst mit dem Quadrat der Bezugshöhe
([[Bezugshöhe der Schneelast]]): bei 600 m sind es 1.58, bei 1000 m schon
3.67 kN/m². Unter rund 391 m gäbe der Ausdruck weniger als 0.9 kN/m²;
dort gilt dieser kleinste Wert (SIA 261:2020, 5.2.6, Gl. (10)).

Die Formel ist an Messungen angepasst: $h_0$ steht darin in Metern, das
Ergebnis kommt in kN/m² heraus.
