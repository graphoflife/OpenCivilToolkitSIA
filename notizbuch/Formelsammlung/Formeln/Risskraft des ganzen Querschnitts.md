---
erzeugt: 2a64b7791106
art: formel
tags: [formel]
normstelle: ["SIA 262:2025, 4.3.1.2", "SIA 262:2025, 4.4.2.3.4, Tabelle 17"]
---
> [!info] Normstellen
> SIA 262:2025, 4.3.1.2 · SIA 262:2025, 4.4.2.3.4, Tabelle 17

$$
N_{Riss} = A_c \cdot f_{ct,eff}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $A_c$ | Betonfläche C30/37 | mm² | Zwischenwert |
| $f_{ct,eff}$ | – | N/mm² | [[Wirksame Zugfestigkeit]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
N_{Riss} = A_c \cdot f_{ct,eff} = 330000\,\mathrm{mm}^{2} \cdot 2.23\,\mathrm{N}/\mathrm{mm}^{2} = 736.2\,\mathrm{kN}
$$

## Im Code

- [[opencivil.nachweis.rissgroessen#protokoll_risskraft_querschnitt|protokoll_risskraft_querschnitt]]

## Themen

- [[Sprödes Versagen unter Zug]]
- [[Zwängung auf Normalkraft]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Reisst der ganze Querschnitt, gibt der Beton die Kraft ab, die er bis dahin
auf Zug getragen hat: seine Fläche mal seine wirksame Zugfestigkeit. Liegen
mehrere Betone im Querschnitt, zählt jeder mit seiner Fläche und seinem
$f_{ctm}$; ein Polygon, das in einem anderen liegt, ersetzt dieses dort. Die
Bewehrung muss die Kraft übernehmen: bei der Zwängung jeder Stab bis zu
seiner zulässigen Spannung, gegen sprödes Versagen bis zu seinem $f_{yd}$,
siehe [[Sprödes Versagen unter Zug]]. Bei der Platte nimmt jede Lage die
gezogene Hälfte, $h_{eff}/2 \cdot b \cdot f_{ct,eff}$ – zusammen derselbe
Gedanke. Bei massigen Bauteilen zählt mit dem Schalter «500 mm» nur die
Randzone, $A_{c,eff}$, und das nur bei der Zwängung (siehe
[[Rissaktive Dicke des gezeichneten Querschnitts]]).
