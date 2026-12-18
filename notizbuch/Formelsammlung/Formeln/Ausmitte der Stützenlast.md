---
erzeugt: a5398a7d83fa
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.3.6.2.4, (57)"
---
> [!info] Normstelle
> SIA 262:2025, 4.3.6.2.4, (57)

*In der Herleitung: «Ausmitte der Stützenlast zum Schwerpunkt des Schnitts»*

$$
e_u = \frac{\sqrt{M_x^{2} + M_y^{2}}}{V_d}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $M_x$ | – | kNm | Zwischenwert |
| $M_y$ | – | kNm | Zwischenwert |
| $V_d$ | – | kN | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
e_u = \frac{\sqrt{M_x^{2} + M_y^{2}}}{V_d} = \frac{\sqrt{\left(420\,\mathrm{kNm}\right)^{2} + \left(0\,\mathrm{kNm}\right)^{2}}}{800\,\mathrm{kN}} = 0.525\,\mathrm{m}
$$

## Gebraucht von

- [[Beiwert k_e]]

## Im Code

- [[opencivil.fundament.durchstanzen#_k_e_schreiben|_k_e_schreiben]]

## Themen

- [[Durchstanzen]]
- [[Durchstanzen der Bodenplatte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Überträgt die Stütze neben ihrer Last ein Moment, steht die Resultierende
ihrer Kraft nicht mehr im Schwerpunkt des Nachweisschnitts, sondern um $e_u$
daneben: der Schnitt wird ungleich beansprucht und trägt weniger
([[Beiwert k_e]]). Das Werkzeug fasst die beiden Momente der Stütze zu ihrer
Resultierenden zusammen und teilt durch die Last (SIA 262:2025, 4.3.6.2.4), im
Beispiel $420\,\mathrm{kNm}/800\,\mathrm{kN} = 0.525$ m.

Es nimmt die Momente oben am Fundament, ohne den Anteil $V \cdot h$ der
Querkräfte, und die ganze Last $V_d$, nicht die um die Pressung im Schnitt
verminderte. Ohne Moment ist $e_u = 0$ und $k_e = 1$. Für den Schnitt in einer
Bodenplatte gilt dieselbe Ausmitte.
