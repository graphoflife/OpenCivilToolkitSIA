---
erzeugt: c8c66a229c04
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 6.2.1.1, (88)"
---
> [!info] Normstelle
> SIA 265:2012, 6.2.1.1, (88)

*In der Herleitung: «Zwei Fugen aussen, die übrigen innen»*

$$
\Sigma k_\beta = 2 \cdot k_{\beta,1} + p_B \cdot k_{\beta,2}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $k_{\beta,1}$ | – | – | [[Hilfswert eines dünnen Seitenholzes]] |
| $p_B$ | – | – | Zwischenwert |
| $k_{\beta,2}$ | – | – | [[Hilfswert eines Mittelholzes]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\Sigma k_\beta = 2 \cdot k_{\beta,1} + p_B \cdot k_{\beta,2} = 2 \cdot 0.959 + 4 \cdot 1.411 = 7.559
$$

## Gebraucht von

- [[Widerstand eines Stabdübels im Holz]]

## Im Code

- [[opencivil.verbindungen.mittel.stabduebel#Schlitztrag.hilfswerte_schreiben|Schlitztrag.hilfswerte_schreiben]]

## Themen

- [[Stabdübel im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Jedes Blech hat zwei Fugen. Die beiden äussersten grenzen an ein Seitenholz,
alle anderen an ein Mittelholz. Mit $m$ Blechen sind es $2 \cdot (m - 1)$
innere Fugen.
