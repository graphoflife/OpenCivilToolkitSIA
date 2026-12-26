---
erzeugt: cea6592b4561
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Quer zum Flansch, am stärker belasteten Ende; ein Moment um die Kante biegt den Steg plastisch»*

$$
\sigma = \frac{1}{b_w \cdot t_w} \cdot \left(N_{Ed} + \frac{6 \cdot M_{\ell,Ed}}{b_w}\right) + \frac{4 \cdot M_{s,Ed}}{b_w \cdot \left(t_w\right)^{2}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b_w$ | – | mm | [[Länge des Stegs hinter einem Blech am freien Knoten]] |
| $t_w$ | – | mm | Zwischenwert |
| $N_{Ed}$ | – | kN | Zwischenwert |
| $M_{\ell,Ed}$ | – | kNm | Zwischenwert |
| $M_{s,Ed}$ | – | kNm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  \sigma &= \frac{1}{b_w \cdot t_w} \cdot \left(N_{Ed} + \frac{6 \cdot M_{\ell,Ed}}{b_w}\right) + \frac{4 \cdot M_{s,Ed}}{b_w \cdot \left(t_w\right)^{2}} \\
  &= \frac{1}{550\,\mathrm{mm} \cdot 9\,\mathrm{mm}} \cdot \left(81.9\,\mathrm{kN} + \frac{6 \cdot 1.62\,\mathrm{kNm}}{550\,\mathrm{mm}}\right) + \frac{4 \cdot 0.393\,\mathrm{kNm}}{550\,\mathrm{mm} \cdot \left(9\,\mathrm{mm}\right)^{2}} \\
  &= 55.4\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_frei#Freieeinleitung|Freieeinleitung._fliessen]]

## Themen

- [[Wand hinter einem Blech]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein Blech auf dem Flansch bringt dem Steg eine Kraft quer zum Flansch, ein
Moment, das am einen Ende zieht und am andern drückt, und ein Moment um seine
Kante. Die ersten zwei verteilen sich elastisch auf die Länge. Das dritte biegt
den Steg aus seiner Ebene heraus; er ist dünn und darf dabei plastisch werden.
