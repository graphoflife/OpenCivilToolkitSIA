---
erzeugt: 9aa3e102c790
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 5.1.4.1"
---
> [!info] Normstelle
> SIA 263:2013, 5.1.4.1

*In der Herleitung: «Querkraft, die ihr Steg trägt»*

$$
V_{K,Rd} = \left(h_{K} - 2 \cdot t_{f,K}\right) \cdot t_{w,K} \cdot \frac{\tau_{y}}{\gamma_{M1}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $h_{K}$ | – | mm | Zwischenwert |
| $t_{f,K}$ | – | mm | Zwischenwert |
| $t_{w,K}$ | – | mm | Zwischenwert |
| $\tau_{y}$ | Fliessschubspannung | N/mm² | Vorgabe |
| $\gamma_{M1}$ | Widerstandsbeiwert für Festigkeits- und Stabilitätsnachweise | – | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  V_{K,Rd} &= \left(h_{K} - 2 \cdot t_{f,K}\right) \cdot t_{w,K} \cdot \frac{\tau_{y,\text{S355}}}{\gamma_{M1,\text{S355}}} \\
  &= \left(100\,\mathrm{mm} - 2 \cdot 10\,\mathrm{mm}\right) \cdot 6\,\mathrm{mm} \cdot \frac{205\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} \\
  &= 93.7\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_fuss#Fussschub._knagge|Fussschub._knagge]]

## Themen

- [[Querkraft am Fuss]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Querkraft geht durch den Steg zwischen den Flanschen, bis er auf Schub
fliesst.
