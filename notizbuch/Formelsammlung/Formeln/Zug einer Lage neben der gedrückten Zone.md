---
erzeugt: 60cce5d64681
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Zug einer Lage: die gedrückte Zone reicht höchstens bis d\_s/2»*

$$
Z_{Rd} = \min\left[A_{s,1} \cdot f_{s,F};\ \max\left[0;\ 0.5 \cdot d_s \cdot b \cdot f_{c,F} - P_{Ed}\right]\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $A_{s,1}$ | – | mm² | [[Stahlquerschnitt einer Lage]] |
| $f_{s,F}$ | – | N/mm² | [[Zugfestigkeit der Stäbe in einer Fuge]] |
| $d_s$ | – | mm | Zwischenwert |
| $b$ | Breite des Streifens, für den die Kräfte gelten | mm | Vorgabe |
| $f_{c,F}$ | – | N/mm² | [[Druckfestigkeit in einer Fuge]] |
| $P_{Ed}$ | – | kN | [[Druck aus der Normalkraft]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  Z_{Rd} &= \min\left[A_{s,1} \cdot f_{s,F};\ \max\left[0;\ 0.5 \cdot d_s \cdot b \cdot f_{c,F} - P_{Ed}\right]\right] \\
  &= \min\left[754\,\mathrm{mm}^{2} \cdot 348\,\mathrm{N}/\mathrm{mm}^{2};\ \max\left[0;\ 0.5 \cdot 209\,\mathrm{mm} \cdot 1000\,\mathrm{mm} \cdot 10\,\mathrm{N}/\mathrm{mm}^{2} - 150\,\mathrm{kN}\right]\right] \\
  &= 262.3\,\mathrm{kN}
\end{aligned}
$$

## Gebraucht von

- [[Biegewiderstand einer Fuge]]
- [[Gedrückte Zone einer Fuge]]

## Im Code

- [[opencivil.verbindungen.nachweise_fuge#Fugenmoment|Fugenmoment._moment]]

## Themen

- [[Normalkraft und Moment in der Fuge]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Stäbe ziehen höchstens, was der Stahl hergibt. Bei viel Druck ist es weniger:
die gedrückte Zone soll nicht tiefer werden als bis zur Hälfte von $d_s$, sonst
bräche der Beton, bevor der Stahl fliesst.
