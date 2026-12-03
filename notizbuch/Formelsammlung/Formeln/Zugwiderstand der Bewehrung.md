---
erzeugt: f21e6589c62b
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.3.1.2"
---
> [!info] Normstelle
> SIA 262:2025, 4.3.1.2

$$
N_{Rd} = A_s \cdot f_{yd}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $A_s$ | Betonstahl B500B | mm² | Zwischenwert |
| $f_{yd}$ | Bemessungswert der Fliessgrenze | N/mm² | [[Bemessungswert der Fliessgrenze]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
N_{Rd} = A_s \cdot f_{yd} = 2491\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 1082.9\,\mathrm{kN} \quad \ge \quad N_{Riss} = 736.2\,\mathrm{kN}
$$

## Im Code

- [[opencivil.nachweis.sproedes_versagen_zug#SproedesVersagenZugQA.pruefe|SproedesVersagenZugQA.pruefe]]

## Themen

- [[Sprödes Versagen unter Zug]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Reisst der ganze Querschnitt, tragen alle Stäbe zusammen die
[[Risskraft des ganzen Querschnitts]], jeder bis zu seinem $f_{yd}$. Liegen
verschiedene Stähle im Querschnitt, zählt jeder mit seiner Fläche und
seiner Fliessgrenze. Spannglieder zählen noch nicht mit, weder mit ihrer
Vorspannung noch mit ihrem Widerstand; ein Hinweis in der Herleitung sagt
es (siehe [[TODO]]).
