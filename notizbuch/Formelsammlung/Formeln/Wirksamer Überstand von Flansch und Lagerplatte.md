---
erzeugt: a01467ab998d
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «So weit neben dem Steg drücken Flansch und Platte zusammen, elastisch»*

$$
c_w = \sqrt{\frac{\left(t_f\right)^{2} \cdot f_{yd} + \left(t\right)^{2} \cdot f_{yd}}{3 \cdot f_{Rd}}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $t_f$ | – | mm | Zwischenwert |
| $f_{yd}$ | Bemessungswert der Streckgrenze | N/mm² | [[Bemessungswert der Streckgrenze]] |
| $t$ | Dicke der Lagerplatte | mm | Vorgabe |
| $f_{Rd}$ | – | N/mm² | [[Druckfestigkeit unter einer Fussplatte]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  c_w &= \sqrt{\frac{\left(t_f\right)^{2} \cdot f_{yd} + \left(t\right)^{2} \cdot f_{yd}}{3 \cdot f_{Rd}}} \\
  &= \sqrt{\frac{\left(10.7\,\mathrm{mm}\right)^{2} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} + \left(20\,\mathrm{mm}\right)^{2} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2}}{3 \cdot 18.57\,\mathrm{N}/\mathrm{mm}^{2}}} \\
  &= 55.9\,\mathrm{mm}
\end{aligned}
$$

## Gebraucht von

- [[Wirksame Breite einer Lagerplatte]]

## Im Code

- [[opencivil.verbindungen.arten.stahlauflager#Stahlauflager|Stahlauflager._flaeche_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Neben dem Steg kragen Flansch und Platte aus, und der Druck von unten biegt sie
weg. Sie liegen nur aufeinander und sind nicht verschweisst: jede trägt ihr
eigenes Moment, zusammen t_f² + t² statt (t_f + t)². Gerechnet ist elastisch,
wie bei der Fussplatte.
