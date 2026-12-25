---
erzeugt: e153a8416697
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Was die Stäbe für Moment und Normalkraft schon brauchen»*

$$
Z_{Ed} = b \cdot f_{c,F} \cdot \left[d_s - \sqrt{d_s^{2} - \frac{2 \cdot \left(M_{Ed} + P_{Ed} \cdot z_s\right)}{b \cdot f_{c,F}}}\right] - P_{Ed}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b$ | Breite des Streifens, für den die Kräfte gelten | mm | Vorgabe |
| $f_{c,F}$ | – | N/mm² | [[Druckfestigkeit in einer Fuge]] |
| $d_s$ | – | mm | Zwischenwert |
| $M_{Ed}$ | – | kNm | Zwischenwert |
| $P_{Ed}$ | – | kN | [[Druck aus der Normalkraft]] |
| $z_s$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  Z_{Ed} &= b \cdot f_{c,F} \cdot \left[d_s - \sqrt{d_s^{2} - \frac{2 \cdot \left(M_{Ed} + P_{Ed} \cdot z_s\right)}{b \cdot f_{c,F}}}\right] - P_{Ed} \\
  &= 1000\,\mathrm{mm} \cdot 10\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left[209\,\mathrm{mm} - \sqrt{\left(209\,\mathrm{mm}\right)^{2} - \frac{2 \cdot \left(35\,\mathrm{kNm} + 150\,\mathrm{kN} \cdot 84\,\mathrm{mm}\right)}{1000\,\mathrm{mm} \cdot 10\,\mathrm{N}/\mathrm{mm}^{2}}}\right] - 150\,\mathrm{kN} \\
  &= 91.7\,\mathrm{kN}
\end{aligned}
$$

## Gebraucht von

- [[Druck in einer Fuge mit Stäben]]

## Im Code

- [[opencivil.verbindungen.nachweise_fuge#Fugenschub._druck|Fugenschub._druck]]

## Themen

- [[Schub in der Fuge]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Das Gleichgewicht um die gezogene Lage gibt die Tiefe des Drucks, und der Druck
abzüglich der Last ist der Zug der Stäbe. Kommt etwas Negatives heraus, drückt die
Last allein genug, und die Stäbe brauchen nichts.
