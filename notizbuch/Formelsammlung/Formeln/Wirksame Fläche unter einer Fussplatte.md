---
erzeugt: 8b6fa70a7b9d
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Wirksame Fläche»*

$$
A_{eff} = 2 \cdot b_f \cdot d_f + b_s \cdot l_s
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b_f$ | – | mm | [[Länge des Streifens unter einem Flansch]] |
| $d_f$ | – | mm | [[Tiefe des Streifens unter einem Flansch]] |
| $b_s$ | – | mm | [[Breite des Streifens unter dem Steg]] |
| $l_s$ | – | mm | [[Länge des Streifens unter dem Steg]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  A_{eff} &= 2 \cdot b_f \cdot d_f + b_s \cdot l_s \\
  &= 2 \cdot 300\,\mathrm{mm} \cdot 126.6\,\mathrm{mm} + 132.2\,\mathrm{mm} \cdot 46.8\,\mathrm{mm} \\
  &= 82144\,\mathrm{mm}^{2}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.arten.stuetzenfuss#Stuetzenfuss|Stuetzenfuss._flaeche_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Zwei Streifen unter den Flanschen und einer unter dem Steg, je ringsum um den
Überstand $c$ breiter. Wo sie sich träfen, zählt nichts doppelt.
