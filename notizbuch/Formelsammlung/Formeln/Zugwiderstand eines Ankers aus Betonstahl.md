---
erzeugt: 76bde989fd32
art: formel
tags: [formel]
normstelle: "SIA 263:2013, Tabelle 16, (77); 6.2.1.4; 6.2.2.7"
---
> [!info] Normstelle
> SIA 263:2013, Tabelle 16, (77); 6.2.1.4; 6.2.2.7

*In der Herleitung: «Was das Gewinde eines Ankers trägt»*

$$
F_{t,Rd} = 0.85 \cdot 0.75 \cdot 0.9 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_{ub}$ | – | N/mm² | [[Zugfestigkeit eines Betonstahls]] |
| $A_s$ | – | mm² | Zwischenwert |
| $\gamma_{M2}$ | Widerstandsbeiwert für Verbindungsmittel und Nettoquerschnitt | – | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  F_{t,Rd} &= 0.85 \cdot 0.75 \cdot 0.9 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} \\
  &= 0.85 \cdot 0.75 \cdot 0.9 \cdot \frac{525\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} \\
  &= 59\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.mittel.anker#gewinde_schreiben|gewinde_schreiben]]

## Themen

- [[Anker auf Zug]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein gerippter Stab mit geschnittenem Gewinde trägt dort weniger als daneben. Der
Beiwert 0.85 gilt für das geschnittene Gewinde, der Beiwert 0.75 für Zugstangen;
der Rest ist der Widerstand einer Schraube auf Zug.
