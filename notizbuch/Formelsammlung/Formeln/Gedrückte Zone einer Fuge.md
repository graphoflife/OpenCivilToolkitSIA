---
erzeugt: cd2ecb3eb959
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Tiefe der gedrückten Zone, wenn alles ausgenützt ist»*

$$
x_R = \frac{Z_{Rd} + P_{Ed}}{b \cdot f_{c,F}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $Z_{Rd}$ | – | kN | [[Zug einer Lage neben der gedrückten Zone]] |
| $P_{Ed}$ | – | kN | [[Druck aus der Normalkraft]] |
| $b$ | Breite des Streifens, für den die Kräfte gelten | mm | Vorgabe |
| $f_{c,F}$ | – | N/mm² | [[Druckfestigkeit in einer Fuge]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
x_R = \frac{Z_{Rd} + P_{Ed}}{b \cdot f_{c,F}} = \frac{262.3\,\mathrm{kN} + 150\,\mathrm{kN}}{1000\,\mathrm{mm} \cdot 10\,\mathrm{N}/\mathrm{mm}^{2}} = 41.2\,\mathrm{mm}
$$

## Gebraucht von

- [[Biegewiderstand einer Fuge]]
- [[Schubwiderstand einer Fuge mit Stäben]]

## Im Code

- [[opencivil.verbindungen.nachweise_fuge#Fugenmoment|Fugenmoment._moment]]
- [[opencivil.verbindungen.nachweise_fuge#Fugenschub._breite|Fugenschub._breite]]

## Themen

- [[Normalkraft und Moment in der Fuge]]
- [[Schub in der Fuge]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Druck ist über die Zone gleich verteilt. Sie ist so tief, dass sie den Zug der
Stäbe und die Last zusammen aufnimmt.
