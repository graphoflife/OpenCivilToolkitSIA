---
erzeugt: 8a9355d3c5f0
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 5.2.2.1, (57)"
---
> [!info] Normstelle
> SIA 265:2012, 5.2.2.1, (57)

*In der Herleitung: «Querkraft, die der Rest des Trägers trägt»*

$$
V_{Rd} = \frac{\eta_w \cdot k_{red} \cdot f_{v,d} \cdot b \cdot h_{ef}}{1.5}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\eta_w$ | Beiwert der Holzfeuchte | – | Vorgabe |
| $k_{red}$ | – | – | [[Minderung an einer Ausklinkung]], Zwischenwert |
| $f_{v,d}$ | Bemessungswert der Schubfestigkeit | N/mm² | Vorgabe |
| $b$ | Breite des Trägers | mm | Vorgabe |
| $h_{ef}$ | – | mm | [[Resthöhe an einer Ausklinkung]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  V_{Rd} &= \frac{\eta_w \cdot k_{red} \cdot f_{v,d} \cdot b \cdot h_{ef}}{1.5} \\
  &= \frac{1 \cdot 0.77 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 200\,\mathrm{mm}}{1.5} \\
  &= 25.9\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_druck#Kerbschub|Kerbschub._schub]]

## Themen

- [[Querkraft an der Ausklinkung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Querkraft geht durch die Resthöhe. In der Mitte eines Rechtecks ist die
Schubspannung das 1.5-Fache des Mittels. Ohne Verstärkung kommt die Minderung für
das Aufreissen dazu.
