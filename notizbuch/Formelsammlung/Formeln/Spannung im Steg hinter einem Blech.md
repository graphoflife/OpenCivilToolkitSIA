---
erzeugt: 655f1b0ae74d
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Quer zum Flansch, am stärker belasteten Ende»*

$$
\sigma = \frac{1}{b_1 \cdot t_w} \cdot \left(H_{Ed} + \frac{6 \cdot M_{Ed}}{b_1}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b_1$ | – | mm | [[Länge des Stegs hinter einem Blech]] |
| $t_w$ | – | mm | Zwischenwert |
| $H_{Ed}$ | – | kN | Zwischenwert |
| $M_{Ed}$ | – | kNm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  \sigma &= \frac{1}{b_1 \cdot t_w} \cdot \left(H_{Ed} + \frac{6 \cdot M_{Ed}}{b_1}\right) \\
  &= \frac{1}{300\,\mathrm{mm} \cdot 6.5\,\mathrm{mm}} \cdot \left(0\,\mathrm{kN} + \frac{6 \cdot 5\,\mathrm{kNm}}{300\,\mathrm{mm}}\right) \\
  &= 51.3\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_einleitung#Blecheinleitung|Blecheinleitung._fliessen]]

## Themen

- [[Steg hinter einem Blech]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Das Blech steht in der Ebene des Stegs und zieht durch den Flansch hindurch
direkt an ihm. Sein Moment verteilt sich linear über die Länge, wie in einem
Balken von der Höhe des Blechs; am Ende ist die Spannung am grössten.
