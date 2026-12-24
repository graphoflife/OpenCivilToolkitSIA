---
erzeugt: 7aff85c1f708
art: formel
tags: [formel]
normstelle: "SIA 265:2012, Anhang A.1, (118)"
---
> [!info] Normstelle
> SIA 265:2012, Anhang A.1, (118)

*In der Herleitung: «Zwei Scherfugen, je mit dem kleineren Hilfswert»*

$$
\Sigma k_\beta = 2 \cdot \min\left(k_{\beta,1};\ k_{\beta,2}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $k_{\beta,1}$ | – | – | Zwischenwert, [[Hilfswert eines Seitenholzes an Holz]] |
| $k_{\beta,2}$ | – | – | [[Hilfswert eines Mittelholzes an Holz]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\Sigma k_\beta = 2 \cdot \min\left(k_{\beta,1};\ k_{\beta,2}\right) = 2 \cdot \min\left(1.414;\ 1.414\right) = 2.828
$$

## Gebraucht von

- [[Widerstand eines Stabdübels im Holz]]

## Im Code

- [[opencivil.verbindungen.mittel.holz_an_holz#Laschentrag.hilfswerte_schreiben|Laschentrag.hilfswerte_schreiben]]

## Themen

- [[Bolzen im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Jede der zwei Fugen trägt so viel, wie das schwächere der beiden Hölzer an ihr
zulässt.
