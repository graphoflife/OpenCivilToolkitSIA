---
erzeugt: 033e8ab55c88
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Der Block hält hinten auf Zug, zwischen den Reihen»*

$$
R_{t,d} = \eta_w \cdot f_{t,0,d} \cdot \Sigma t \cdot \left(n_1 - 1\right) \cdot \left(a_2 - d\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\eta_w$ | Beiwert der Holzfeuchte | – | Vorgabe |
| $f_{t,0,d}$ | Bemessungswert der Zugfestigkeit in Faserrichtung | N/mm² | Vorgabe |
| $\Sigma t$ | – | mm | Zwischenwert |
| $n_1$ | Reihen übereinander | – | Vorgabe |
| $a_2$ | Abstand der Reihen quer zur Faser | mm | Vorgabe |
| $d$ | Durchmesser der Stabdübel | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  R_{t,d} &= \eta_w \cdot f_{t,0,d} \cdot \Sigma t \cdot \left(n_1 - 1\right) \cdot \left(a_2 - d\right) \\
  &= 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 150\,\mathrm{mm} \cdot \left(3 - 1\right) \cdot \left(50\,\mathrm{mm} - 12\,\mathrm{mm}\right) \\
  &= 136.8\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_holz#HolzImAnschluss._block|HolzImAnschluss._block]]

## Themen

- [[Holz im Anschluss]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Hinter dem letzten Stabdübel muss das Holz zwischen den Reihen den ganzen Block
auf Zug halten. Quer zur Faser weiter auseinander stehende Reihen helfen darum
doppelt: Die Stirn wird breiter, und die Stabdübel stören sich weniger. Eine
Formel dafür nennt die SIA 265 von 2012 nicht; gerechnet ist einfach Zug auf
der übrig bleibenden Fläche, nach Vorgabe ([[Annahmen]]).
