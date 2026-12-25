---
erzeugt: b89aba22b5ac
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

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  F_{D,Rd} &= \frac{0.5 \cdot \left(t_{w,S}\right)^{2} \cdot f_y}{\gamma_{M1}} \cdot \sqrt{\frac{E_a}{f_y} \cdot \frac{t_{f,S}}{t_{w,S}}} \cdot \beta_1 \cdot \beta_2 \cdot \beta_3 \cdot \beta_4 \\
  &= \frac{0.5 \cdot \left(6.5\,\mathrm{mm}\right)^{2} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} \cdot \sqrt{\frac{210000\,\mathrm{N}/\mathrm{mm}^{2}}{355\,\mathrm{N}/\mathrm{mm}^{2}} \cdot \frac{10\,\mathrm{mm}}{6.5\,\mathrm{mm}}} \cdot 1.189 \cdot 1.472 \cdot 1.059 \cdot 0.5 \\
  &= 199.8\,\mathrm{kN}
\end{aligned}
$$

## Gebraucht von

- [[Flanschkraft auf Druck]]

## Im Code

- [[opencivil.verbindungen.arten.rahmenknoten#Rahmenknoten._druck_schreiben|Rahmenknoten._druck_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein schlanker Steg beult oder faltet sich unter der Kraft, bevor er überall
fliesst. Die Formel stammt aus Versuchen; vier Beiwerte erfassen Flansch, Steg,
Lastlänge und Druck in der Stütze. Bei gedrungenen Stützen ist
[[Krafteinleitung ohne Rippen]] kleiner.
