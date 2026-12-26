---
erzeugt: 23cafaa0b9f6
art: formel
tags: [formel]
normstelle: "SN EN 1992-4, 7.2.2.5, aus zweiter Hand"
---
> [!info] Normstelle
> SN EN 1992-4, 7.2.2.5, aus zweiter Hand

*In der Herleitung: «Der Ausbruch der Kante vor einem Bolzen allein, in N und mm»*

$$
V^{0}_{Rk,c} = k_9 \cdot \left(d\right)^{\alpha} \cdot \left(l_f\right)^{\beta} \cdot \sqrt{f_{ck}} \cdot \left(c_1\right)^{1.5}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $k_9$ | – | – | Zwischenwert |
| $d$ | Durchmesser des Schafts | mm | Vorgabe |
| $\alpha$ | – | – | [[Hochzahl α des Kantenbruchs]] |
| $l_f$ | – | mm | Zwischenwert |
| $\beta$ | – | – | [[Hochzahl β des Kantenbruchs]] |
| $f_{ck}$ | Charakteristische Zylinderdruckfestigkeit | N/mm² | Vorgabe |
| $c_1$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  V^{0}_{Rk,c} &= k_9 \cdot \left(d\right)^{\alpha} \cdot \left(l_f\right)^{\beta} \cdot \sqrt{f_{ck}} \cdot \left(c_1\right)^{1.5} \\
  &= 2.4 \cdot \left(22\,\mathrm{mm}\right)^{0.036} \cdot \left(190\,\mathrm{mm}\right)^{0.043} \cdot \sqrt{30\,\mathrm{N}/\mathrm{mm}^{2}} \cdot \left(1500\,\mathrm{mm}\right)^{1.5} \\
  &= 1068.1\,\mathrm{kN}
\end{aligned}
$$

## Gebraucht von

- [[Kantenbruch vor mehreren Kopfbolzen]]

## Im Code

- [[opencivil.verbindungen.mittel.kopfbolzen#kante_schreiben|kante_schreiben]]

## Themen

- [[Beton auf Schub]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Drückt ein Bolzen gegen eine nahe Kante, bricht vor ihm ein Stück aus. Am
meisten zählt der Abstand c_1 zur Kante; Schaft und Länge des Bolzens gehen nur
schwach ein. Der Beiwert k_9 ist in gerissenem Beton 1.7, in ungerissenem 2.4.
Die Formel gilt in N und mm.
