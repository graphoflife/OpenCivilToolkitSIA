---
erzeugt: 1281b7de4516
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 4.6.3.1, (16)"
---
> [!info] Normstelle
> SIA 263:2013, 4.6.3.1, (16)

*In der Herleitung: «Dasselbe, wenn von beiden Seiten gleich viel drückt»*

$$
F_{B1,Rd} = \frac{3 \cdot \left(t_w\right)^{2} \cdot f_y}{\gamma_{M1}} \cdot \sqrt{\frac{E_a \cdot t_f}{f_y \cdot \left(h_{St} - t_f\right)}} \cdot \beta_1 \cdot \beta_3 \cdot \beta_4
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $t_w$ | – | mm | Zwischenwert |
| $f_y$ | Streckgrenze | N/mm² | Vorgabe |
| $\gamma_{M1}$ | Widerstandsbeiwert für Festigkeits- und Stabilitätsnachweise | – | Vorgabe |
| $E_a$ | Elastizitätsmodul des Baustahls | N/mm² | Vorgabe |
| $t_f$ | – | mm | Zwischenwert |
| $h_{St}$ | – | mm | Zwischenwert |
| $\beta_1$ | – | – | [[Beiwert β₁ einer Krafteinleitung]] |
| $\beta_3$ | – | – | [[Beiwert β₃ einer Krafteinleitung]] |
| $\beta_4$ | – | – | [[Beiwert β₄ einer Krafteinleitung]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  F_{B1,Rd} &= \frac{3 \cdot \left(t_w\right)^{2} \cdot f_y}{\gamma_{M1}} \cdot \sqrt{\frac{E_a \cdot t_f}{f_y \cdot \left(h_{St} - t_f\right)}} \cdot \beta_1 \cdot \beta_3 \cdot \beta_4 \\
  &= \frac{3 \cdot \left(6.5\,\mathrm{mm}\right)^{2} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} \cdot \sqrt{\frac{210000\,\mathrm{N}/\mathrm{mm}^{2} \cdot 10\,\mathrm{mm}}{355\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left(190\,\mathrm{mm} - 10\,\mathrm{mm}\right)}} \cdot 1.189 \cdot 1.059 \cdot 0.86 \\
  &= 266.2\,\mathrm{kN}
\end{aligned}
$$

## Gebraucht von

- [[Ausnützung unter Druck von beiden Seiten]]

## Im Code

- [[opencivil.verbindungen.mittel.krafteinleitung#beidseitig_schreiben|beidseitig_schreiben]]

## Themen

- [[Druck von beiden Seiten]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Drückt es links und rechts gleich, geht die Kraft quer durch die Stütze, und der
Steg ist dazwischen ein Druckstab, der knickt. Das ist ungünstiger als eine
Kraft von einer Seite, die sich als Schub verteilt: bei einer HEA 200 bleiben
etwa drei Viertel. Der Beiwert β₂ entfällt.
