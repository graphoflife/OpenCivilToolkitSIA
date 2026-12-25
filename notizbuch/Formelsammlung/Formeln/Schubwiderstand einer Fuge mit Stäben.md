---
erzeugt: 1e06195f32be
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.3.4.3.2, (54), Tabelle 11"
---
> [!info] Normstelle
> SIA 262:2025, 4.3.4.3.2, (54), Tabelle 11

*In der Herleitung: «Haftung und Reibung zusammen, höchstens was der Beton neben der Fuge trägt»*

$$
V_{Rd} = \min\left[k_{c\tau} \cdot \tau_{cd} \cdot b \cdot x + k_{c\sigma} \cdot F_c;\ 0.30 \cdot f_{c,F} \cdot b \cdot d_v\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $k_{c\tau}$ | – | – | Zwischenwert |
| $\tau_{cd}$ | Bemessungswert der Schubspannungsgrenze | N/mm² | [[Bemessungswert der Schubspannungsgrenze]] |
| $b$ | Breite des Streifens, für den die Kräfte gelten | mm | Vorgabe |
| $x$ | – | mm | [[Gedrückte Zone einer Fuge]], Zwischenwert, [[Gedrückte Breite einer Fuge unter Moment und Druck]] |
| $k_{c\sigma}$ | – | – | Zwischenwert |
| $F_c$ | – | kN | [[Druck in einer Fuge mit Stäben]] |
| $f_{c,F}$ | – | N/mm² | [[Druckfestigkeit in einer Fuge]] |
| $d_v$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  V_{Rd} &= \min\left[k_{c\tau} \cdot \tau_{cd} \cdot b \cdot x + k_{c\sigma} \cdot F_c;\ 0.30 \cdot f_{c,F} \cdot b \cdot d_v\right] \\
  &= \min\left[0.27 \cdot 1.1\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1000\,\mathrm{mm} \cdot 24.2\,\mathrm{mm} + 0.6 \cdot 582.8\,\mathrm{kN};\ 0.30 \cdot 10\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1000\,\mathrm{mm} \cdot 209\,\mathrm{mm}\right] \\
  &= 356.8\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_fuge#Fugenschub.fall|Fugenschub.fall]]

## Themen

- [[Schub in der Fuge]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Zwei Dinge halten eine Fuge gegen das Gleiten: sie haftet, wo sie gedrückt ist, und
sie reibt. Wie viel, hängt von der Oberfläche ab; eine raue haftet fast doppelt so
gut wie eine glatte. Mehr als der Beton neben der Fuge trägt sie nie: das ist die
zweite Grenze.
