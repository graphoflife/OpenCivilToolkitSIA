---
erzeugt: e7348ed522cc
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Fliessmoment der Wand je Länge, neben der Längsspannung»*

$$
m_{Rd} = \frac{\left(t\right)^{2} \cdot f_{yd}}{4} \cdot \left(1 - \left(\eta_x\right)^{2}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $t$ | – | mm | Zwischenwert |
| $f_{yd}$ | Bemessungswert der Streckgrenze | N/mm² | [[Bemessungswert der Streckgrenze]] |
| $\eta_x$ | – | – | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  m_{Rd} &= \frac{\left(t\right)^{2} \cdot f_{yd,\text{S355}}}{4} \cdot \left(1 - \left(\eta_x\right)^{2}\right) \\
  &= \frac{\left(10\,\mathrm{mm}\right)^{2} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2}}{4} \cdot \left(1 - \left(0.028\right)^{2}\right) \\
  &= 8.45\,\mathrm{kN}
\end{aligned}
$$

## Gebraucht von

- [[Wand mit Fliesslinien um ein Blech]]

## Im Code

- [[opencivil.verbindungen.nachweise_frei#Freieeinleitung|Freieeinleitung._biegung]]

## Themen

- [[Wand hinter einem Blech]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein Streifen der Wand trägt plastisch sein Quadrat der Dicke, durch vier, mal
die Streckgrenze. Ist der Stab an dieser Stelle längs schon gedrückt oder
gezogen, bleibt der Wand weniger: der Abzug mit dem Quadrat der Längsspannung
ist derselbe wie bei einem Rechteck unter Normalkraft und Moment.
