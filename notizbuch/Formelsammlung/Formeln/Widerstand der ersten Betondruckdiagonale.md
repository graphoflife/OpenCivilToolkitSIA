---
erzeugt: e6caadbf6c1b
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.3.6.5.8, (70)"
---
> [!info] Normstelle
> SIA 262:2025, 4.3.6.5.8, (70)

*In der Herleitung: «Widerstand der ersten Betondruckdiagonale an der gestützten Fläche»*

$$
V_{Rd,max} = \min\left[k_{sys} \cdot k_r;\ 3.5\right] \cdot \tau_{cd} \cdot d_v \cdot u
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $k_{sys}$ | – | – | Zwischenwert |
| $k_r$ | – | – | [[Beiwert k_r]] |
| $\tau_{cd}$ | – | N/mm² | Zwischenwert |
| $d_v$ | – | mm | [[Wirksame Höhe ohne Abzug]] |
| $u$ | – | mm | [[Wirksamer Umfang des Nachweisschnitts]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  V_{Rd,max} &= \min\left[k_{sys} \cdot k_r;\ 3.5\right] \cdot \tau_{cd} \cdot d_v \cdot u \\
  &= \min\left[2.53 \cdot 0.699;\ 3.5\right] \cdot 1.0954\,\mathrm{N}/\mathrm{mm}^{2} \cdot 229\,\mathrm{mm} \cdot 2087\,\mathrm{mm} \\
  &= 927.7\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.durchstanzen.mit_bewehrung#_diagonale_schreiben|_diagonale_schreiben]]

## Themen

- [[Durchstanzen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Auch mit beliebig viel Durchstanzbewehrung bricht die Platte irgendwann an
der ersten Druckdiagonale, die an die gestützte Fläche grenzt. Die Norm
begrenzt den Widerstand darum auf $2 \cdot k_r$, höchstens 3.5, mal
$\tau_{cd} \cdot d_v \cdot u$ (4.3.6.5.8). Beide Faktoren dürfen höher sein,
wenn Versuche es belegen (4.3.6.5.9): für ancoPLUS lässt das Gutachten des
Herstellers bis $3 \cdot k_r$ zu, je nachdem, wie tief die Köpfe auf der
Druckseite liegen. Liegen sie tiefer als $d_v/6$, ist der Widerstand
zudem um 30 % kleiner (5.5.3.11). Geht dieser Nachweis nicht auf, hilft nur
eine grössere Stütze, eine dickere Platte, ein besserer Beton oder ein
Stahlpilz.
