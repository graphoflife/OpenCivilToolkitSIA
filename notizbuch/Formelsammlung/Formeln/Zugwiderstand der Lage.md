---
erzeugt: a1dafa775302
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.3.1.2"
---
> [!info] Normstelle
> SIA 262:2025, 4.3.1.2

$$
N_{Rd,2,x} = A_{s,2,x} \cdot f_{yd}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $A_{s,2,x}$ | – | mm² | [[Bewehrung der Lage]] |
| $f_{yd}$ | Bemessungswert der Fliessgrenze | N/mm² | [[Bemessungswert der Fliessgrenze]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  N_{Rd,2,x} &= A_{s,2,x} \cdot f_{yd} \\
  &= 2450\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} \\
  &= 1065.4\,\mathrm{kN} \quad \ge \quad N_{Riss} = 378.3\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.nachweis.sproedes_versagen_zug#SproedesVersagenZug.protokoll_lage|SproedesVersagenZug.protokoll_lage]]

## Themen

- [[Sprödes Versagen unter Zug]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Was eine Lage an Zug trägt, bis sie fliesst: ihre Fläche mal den
[[Bemessungswert der Fliessgrenze]]. Der Nachweis gegen sprödes Versagen
verlangt, dass das die [[Risskraft der gezogenen Querschnittshälfte]]
übertrifft. Dieselbe Rechnung wie die [[Aufnehmbare Risskraft]] der
Zwängung, nur mit $f_{yd}$ statt der zulässigen Spannung. Bei normaler
Anforderung ist diese $f_{yk}$: dann braucht der Zug 15 % mehr Bewehrung
als die Zwängung.
