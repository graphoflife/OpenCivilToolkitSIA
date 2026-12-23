---
erzeugt: b4101e7f02b9
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Streifen am Rand, der nicht drückt: der Rest hat dort seinen Schwerpunkt»*

$$
\delta = \frac{H_{r}}{2} + e - \sqrt{\left(\frac{H_{r}}{2} + e\right)^{2} - \frac{2 \cdot e \cdot A_{eff}}{B_{r}}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $H_{r}$ | – | mm | Zwischenwert |
| $e$ | – | mm | [[Ausmitte am Stützenfuss]] |
| $A_{eff}$ | – | mm² | Zwischenwert |
| $B_{r}$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  \delta &= \frac{H_{r}}{2} + e - \sqrt{\left(\frac{H_{r}}{2} + e\right)^{2} - \frac{2 \cdot e \cdot A_{eff}}{B_{r}}} \\
  &= \frac{300\,\mathrm{mm}}{2} + 4.9\,\mathrm{mm} - \sqrt{\left(\frac{300\,\mathrm{mm}}{2} + 4.9\,\mathrm{mm}\right)^{2} - \frac{2 \cdot 4.9\,\mathrm{mm} \cdot 82144\,\mathrm{mm}^{2}}{300\,\mathrm{mm}}} \\
  &= 8.9\,\mathrm{mm}
\end{aligned}
$$

## Gebraucht von

- [[Gedrückte Fläche unter einer Fussplatte]]

## Im Code

- [[opencivil.verbindungen.nachweise_fuss#Fussdruck._neben_der_mitte|Fussdruck._neben_der_mitte]]

## Themen

- [[Druck unter der Fussplatte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Schwerpunkt der gedrückten Fläche muss dort liegen, wo der Druck wirkt, also
um $e$ neben der Mitte. Fällt am anderen Rand ein Streifen der Breite $\delta$
weg, rückt er dorthin:

$$
\left(A - B_r \cdot \delta\right) \cdot e = B_r \cdot \delta \cdot
\frac{H_r - \delta}{2}
$$

Aufgelöst nach $\delta$ ergibt das die Formel oben. Der Streifen muss ganz unter
einem Flansch liegen; sonst bräuchte es Anker auf Zug.
