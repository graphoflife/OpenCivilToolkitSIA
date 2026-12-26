---
erzeugt: 22bd7f0212df
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 4.6.3.1, (15)"
---
> [!info] Normstelle
> SIA 263:2013, 4.6.3.1, (15)

*In der Herleitung: «Der Steg der Stütze, bis er ausweicht»*

$$
F_{D,Rd} = \frac{0.5 \cdot \left(t_{w,S}\right)^{2} \cdot f_y}{\gamma_{M1}} \cdot \sqrt{\frac{E_a}{f_y} \cdot \frac{t_{f,S}}{t_{w,S}}} \cdot \beta_1 \cdot \beta_2 \cdot \beta_3 \cdot \beta_4
$$

*In der Herleitung: «Der Steg, bis er ausweicht»*

$$
F_{D,Rd} = \frac{0.5 \cdot \left(t_w\right)^{2} \cdot f_{y}}{\gamma_{M1}} \cdot \sqrt{\frac{E_{a}}{f_{y}} \cdot \frac{t_f}{t_w}} \cdot \beta_1 \cdot \beta_2 \cdot \beta_3
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $t_{w,S}$ | – | mm | Zwischenwert |
| $f_y$ | Streckgrenze | N/mm² | Vorgabe |
| $\gamma_{M1}$ | Widerstandsbeiwert für Festigkeits- und Stabilitätsnachweise | – | Vorgabe |
| $E_a$ | Elastizitätsmodul des Baustahls | N/mm² | Vorgabe |
| $t_{f,S}$ | – | mm | Zwischenwert |
| $\beta_1$ | – | – | [[Beiwert β₁ einer Krafteinleitung]] |
| $\beta_2$ | – | – | [[Beiwert β₂ einer Krafteinleitung]] |
| $\beta_3$ | – | – | [[Beiwert β₃ einer Krafteinleitung]] |
| $\beta_4$ | – | – | [[Beiwert β₄ einer Krafteinleitung]] |
| $t_w$ | – | mm | Zwischenwert |
| $f_{y}$ | Streckgrenze | N/mm² | Vorgabe |
| $E_{a}$ | Elastizitätsmodul des Baustahls | N/mm² | Vorgabe |
| $t_f$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  F_{D,Rd} &= \frac{0.5 \cdot \left(t_{w,S}\right)^{2} \cdot f_y}{\gamma_{M1}} \cdot \sqrt{\frac{E_a}{f_y} \cdot \frac{t_{f,S}}{t_{w,S}}} \cdot \beta_1 \cdot \beta_2 \cdot \beta_3 \cdot \beta_4 \\
  &= \frac{0.5 \cdot \left(6.5\,\mathrm{mm}\right)^{2} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} \cdot \sqrt{\frac{210000\,\mathrm{N}/\mathrm{mm}^{2}}{355\,\mathrm{N}/\mathrm{mm}^{2}} \cdot \frac{10\,\mathrm{mm}}{6.5\,\mathrm{mm}}} \cdot 1.189 \cdot 1.472 \cdot 1.059 \cdot 0.5 \\
  &= 199.8\,\mathrm{kN}
\end{aligned}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  F_{D,Rd} &= \frac{0.5 \cdot \left(t_w\right)^{2} \cdot f_{y,\text{S355}}}{\gamma_{M1,\text{S355}}} \cdot \sqrt{\frac{E_{a,\text{S355}}}{f_{y,\text{S355}}} \cdot \frac{t_f}{t_w}} \cdot \beta_1 \cdot \beta_2 \cdot \beta_3 \\
  &= \frac{0.5 \cdot \left(11\,\mathrm{mm}\right)^{2} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} \cdot \sqrt{\frac{210000\,\mathrm{N}/\mathrm{mm}^{2}}{355\,\mathrm{N}/\mathrm{mm}^{2}} \cdot \frac{19\,\mathrm{mm}}{11\,\mathrm{mm}}} \cdot 1.121 \cdot 1.533 \cdot 1.474 \\
  &= 1656.2\,\mathrm{kN}
\end{aligned}
$$

## Gebraucht von

- [[Ausnützung unter Druck von beiden Seiten]]
- [[Flanschkraft auf Druck]]

## Im Code

- [[opencivil.verbindungen.mittel.krafteinleitung#ausweichen_schreiben|ausweichen_schreiben]]

## Themen

- [[Verbindungen]]
- [[Steg hinter einem Blech]]
- [[Druck von beiden Seiten]]
- [[Wand hinter einem Blech]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein schlanker Steg beult oder faltet sich unter der Kraft, bevor er überall
fliesst. Die Formel stammt aus Versuchen; vier Beiwerte erfassen Flansch, Steg,
Lastlänge und Druck in der Stütze. Bei gedrungenen Stützen ist
[[Krafteinleitung ohne Rippen]] kleiner.
