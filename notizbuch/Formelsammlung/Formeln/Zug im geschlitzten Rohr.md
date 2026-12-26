---
erzeugt: fd2cce58f30c
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 5.1.2.1, (39)"
---
> [!info] Normstelle
> SIA 263:2013, 5.1.2.1, (39)

*In der Herleitung: «Zug am Ende des Schlitzes»*

$$
N_{Rd,net} = \frac{0.9 \cdot f_u \cdot U \cdot A_{net}}{\gamma_{M2}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_u$ | Zugfestigkeit | N/mm² | Vorgabe |
| $U$ | – | – | [[Schubverzug an einem geschlitzten Rohr]], Zwischenwert |
| $A_{net}$ | – | mm² | [[Fläche eines geschlitzten Rohrs]] |
| $\gamma_{M2}$ | Widerstandsbeiwert für Verbindungsmittel und Nettoquerschnitt | – | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  N_{Rd,net} &= \frac{0.9 \cdot f_u \cdot U \cdot A_{net}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 0.766 \cdot 1733\,\mathrm{mm}^{2}}{1.25} \\
  &= 487.3\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_rohr#RohrAmSchlitz.fall|RohrAmSchlitz.fall]]

## Themen

- [[Rohr am Schlitz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Am Ende des Schlitzes ist das Rohr am schwächsten: es fehlt der Schlitz, und
nicht jede Wand trägt schon mit. Dort darf es bis nahe an die Zugfestigkeit.
