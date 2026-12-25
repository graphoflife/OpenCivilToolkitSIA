---
erzeugt: 931385bf8a4a
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 4.6.3.1, (15)"
---
> [!info] Normstelle
> SIA 263:2013, 4.6.3.1, (15)

*In der Herleitung: «Der Steg der Stütze, bis er ausweicht»*

$$
F_{D,o,Rd} = \frac{0.5 \cdot \left(t_{w,S}\right)^{2} \cdot f_{y}}{\gamma_{M1}} \cdot \sqrt{\frac{E_{a}}{f_{y}} \cdot \frac{t_{f,S}}{t_{w,S}}} \cdot \beta_1 \cdot \beta_2 \cdot \beta_3 \cdot \beta_4 \cdot k_{E,o}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $t_{w,S}$ | – | mm | Zwischenwert |
| $f_{y}$ | Streckgrenze | N/mm² | Vorgabe |
| $\gamma_{M1}$ | Widerstandsbeiwert für Festigkeits- und Stabilitätsnachweise | – | Vorgabe |
| $E_{a}$ | Elastizitätsmodul des Baustahls | N/mm² | Vorgabe |
| $t_{f,S}$ | – | mm | Zwischenwert |
| $\beta_1$ | – | – | [[Beiwert β₁ einer Krafteinleitung]] |
| $\beta_2$ | – | – | [[Beiwert β₂ einer Krafteinleitung]] |
| $\beta_3$ | – | – | [[Beiwert β₃ einer Krafteinleitung]] |
| $\beta_4$ | – | – | [[Beiwert β₄ einer Krafteinleitung]] |
| $k_{E,o}$ | – | – | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  F_{D,o,Rd} &= \frac{0.5 \cdot \left(t_{w,S}\right)^{2} \cdot f_{y,\text{S355}}}{\gamma_{M1,\text{S355}}} \cdot \sqrt{\frac{E_{a,\text{S355}}}{f_{y,\text{S355}}} \cdot \frac{t_{f,S}}{t_{w,S}}} \cdot \beta_1 \cdot \beta_2 \cdot \beta_3 \cdot \beta_4 \cdot k_{E,o} \\
  &= \frac{0.5 \cdot \left(12\,\mathrm{mm}\right)^{2} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} \cdot \sqrt{\frac{210000\,\mathrm{N}/\mathrm{mm}^{2}}{355\,\mathrm{N}/\mathrm{mm}^{2}} \cdot \frac{23\,\mathrm{mm}}{12\,\mathrm{mm}}} \cdot 1.069 \cdot 1.242 \cdot 1.037 \cdot 0.5 \cdot 0.538 \\
  &= 303.3\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.arten.rahmenknoten#Rahmenknoten._druck_schreiben|Rahmenknoten._druck_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Am Rand hält der Steg nur auf einer Seite dagegen. Darum gilt dort die Hälfte
von [[Krafteinleitung, bis der Steg ausweicht]]; ab der halben Profilhöhe gilt
alles, dazwischen gerade ausgemittelt.
