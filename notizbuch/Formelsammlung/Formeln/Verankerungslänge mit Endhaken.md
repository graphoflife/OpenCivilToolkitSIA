---
erzeugt: e98ff40a2e7e
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 5.2.5.8"
---
> [!info] Normstelle
> SIA 262:2025, 5.2.5.8

*In der Herleitung: «Mit Haken am Ende: 15 Durchmesser kürzer»*

$$
l_{b,h} = \max\left[l_{bd} - 15 \cdot \varnothing;\ 10 \cdot \varnothing\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $l_{bd}$ | – | mm | [[Verankerungslänge nach Näherungsstufe 2]] |
| $\varnothing$ | Durchmesser der Stäbe durch die Fuge | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  l_{b,h} &= \max\left[l_{bd} - 15 \cdot \varnothing;\ 10 \cdot \varnothing\right] \\
  &= \max\left[331\,\mathrm{mm} - 15 \cdot 12\,\mathrm{mm};\ 10 \cdot 12\,\mathrm{mm}\right] \\
  &= 151\,\mathrm{mm}
\end{aligned}
$$

## Im Code

- [[opencivil.nachweis.verankerung#haken_schreiben|haken_schreiben]]

## Themen

- [[Länge der Stäbe]]
- [[Verankerung des Zugbands]]
- [[Verankerung der Stäbe unten]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein Haken stützt sich in seiner Biegung auf den Beton und nimmt dem geraden Stück
einen Teil der Kraft ab. Ganz ersetzen kann er es nicht: zehn Durchmesser bleiben.
