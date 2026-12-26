---
erzeugt: ac7dc4ffb1d8
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 5.1.6.2, (45)"
---
> [!info] Normstelle
> SIA 263:2013, 5.1.6.2, (45)

*In der Herleitung: «Biegewiderstand neben N»*

$$
M_{y,N,Rd} = \min\left[M_{y,Rd} \cdot \xi \cdot \left(1 - n\right);\ M_{y,Rd}\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $M_{y,Rd}$ | – | kNm | [[Biegewiderstand einer Stütze am Knoten]] |
| $\xi$ | – | – | [[Beiwert für Biegung mit Normalkraft]] |
| $n$ | – | – | [[Bezogene Normalkraft einer Stütze am Knoten]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  M_{y,N,Rd} &= \min\left[M_{y,Rd} \cdot \xi \cdot \left(1 - n\right);\ M_{y,Rd}\right] \\
  &= \min\left[145.3\,\mathrm{kNm} \cdot 1.148 \cdot \left(1 - 0.236\right);\ 145.3\,\mathrm{kNm}\right] \\
  &= 127.4\,\mathrm{kNm}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_stahlknoten#Knotenstuetze._mit_normalkraft|Knotenstuetze._mit_normalkraft]]

## Themen

- [[Stütze am Knoten]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Was vom Querschnitt übrig bleibt, wenn die Normalkraft ihren Teil genommen hat.
Solange er nur in der Mitte des Stegs liegt, bleibt der volle Biegewiderstand.
