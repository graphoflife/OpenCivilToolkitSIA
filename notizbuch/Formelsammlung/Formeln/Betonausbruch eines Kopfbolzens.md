---
erzeugt: 4a99927c51ad
art: formel
tags: [formel]
normstelle: "SN EN 1992-4, 7.2.1.4, aus zweiter Hand"
---
> [!info] Normstelle
> SN EN 1992-4, 7.2.1.4, aus zweiter Hand

*In der Herleitung: «Der Kegel eines Bolzens allein, in N und mm»*

$$
N^{0}_{Rk,c} = k_1 \cdot \sqrt{f_{ck}} \cdot \left(h_{ef}\right)^{1.5} \quad \left(f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ h_{ef}\ \text{in}\ \mathrm{mm}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $k_1$ | – | – | Zwischenwert |
| $f_{ck}$ | Charakteristische Zylinderdruckfestigkeit | N/mm² | Vorgabe |
| $h_{ef}$ | – | mm | [[Wirksame Tiefe eines Kopfbolzens]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  N^{0}_{Rk,c} &= k_1 \cdot \sqrt{f_{ck}} \cdot \left(h_{ef}\right)^{1.5} \\
  &= 8.9 \cdot \sqrt{30} \cdot \left(140\right)^{1.5} \\
  &= 80.8\,\mathrm{kN} \quad \left(f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ h_{ef}\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

## Gebraucht von

- [[Betonausbruch mehrerer Kopfbolzen]]
- [[Rückwärtiger Betonausbruch von Kopfbolzen]]

## Im Code

- [[opencivil.verbindungen.mittel.kopfbolzen#kegel_schreiben|kegel_schreiben]]

## Themen

- [[Beton auf Zug]]
- [[Beton auf Schub]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Zieht man an einem Bolzen, reisst er einen flachen Kegel aus dem Beton, der am
Kopf beginnt und an der Oberfläche rund dreimal so breit ist, wie er tief ist.
Der Beton trägt dabei auf Zug. Darum wächst die Kraft mit der Wurzel der
Druckfestigkeit, und mit der Tiefe hoch 1.5 statt im Quadrat: tiefe Kegel
reissen bei kleinerer Spannung. Der Beiwert k_1 ist in gerissenem Beton 8.9, in
ungerissenem 12.7. Die Formel gilt in N und mm.
