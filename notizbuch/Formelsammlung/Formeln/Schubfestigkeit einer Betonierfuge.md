---
erzeugt: 394b88f28cdf
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.3.4.3.2, (54), Tabelle 11"
---
> [!info] Normstelle
> SIA 262:2025, 4.3.4.3.2, (54), Tabelle 11

*In der Herleitung: «Schubfestigkeit der Fuge»*

$$
\tau_{cd,red} = \min\left(k_{c\tau} \cdot \tau_{cd} + k_{c\sigma} \cdot \sigma_d;\; 0.30 \cdot 0.5 \cdot f_{cd}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $k_{c\tau}$ | – | – | Zwischenwert |
| $\tau_{cd}$ | Bemessungswert der Schubspannungsgrenze | N/mm² | [[Bemessungswert der Schubspannungsgrenze]] |
| $k_{c\sigma}$ | – | – | Zwischenwert |
| $\sigma_d$ | – | N/mm² | [[Druck in der Fuge]] |
| $f_{cd}$ | Bemessungswert der Betondruckfestigkeit | N/mm² | [[Bemessungswert der Betondruckfestigkeit]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  \tau_{cd,red} &= \min\left(k_{c\tau} \cdot \tau_{cd} + k_{c\sigma} \cdot \sigma_d;\; 0.30 \cdot 0.5 \cdot f_{cd}\right) \\
  &= \min\left(0.27 \cdot 1.1\,\mathrm{N}/\mathrm{mm}^{2} + 0.6 \cdot 0.1\,\mathrm{N}/\mathrm{mm}^{2};\; 0.30 \cdot 0.5 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2}\right) \\
  &= 0.35\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

## Gebraucht von

- [[Widerstand der Fuge gegen Abscheren]]

## Im Code

- [[opencivil.stuetzmauer.unbewehrt#Abscheren.in_der_fuge|Abscheren.in_der_fuge]]

## Themen

- [[Abscheren in der Mauer]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Wo eine Etappe auf der andern steht, hält zweierlei: der Beton haftet,
$k_{c\tau} \cdot \tau_{cd}$, und der Druck gibt Reibung,
$k_{c\sigma} \cdot \sigma_d$. Wie viel, hängt davon ab, wie rau die Fuge ist:
von sehr glatt (0.033 und 0.5) bis verzahnt (0.50 und 0.9). Die obere Grenze
schützt den Beton neben der Fuge; dass sie $k_c$ = 0.5 enthält, ist unsere
Lesart auf der sicheren Seite ([[Annahmen]]).
