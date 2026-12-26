---
erzeugt: 83e3015c2463
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Längsspannung der Stütze an dieser Stelle, bezogen auf f\_yd»*

$$
\eta_{x,1} = \min\left[\frac{1}{f_{yd}} \cdot \left(\frac{N_{Ed}}{A} + \frac{M_{Ed}}{W_{el,y}}\right);\ 1\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_{yd}$ | Bemessungswert der Streckgrenze | N/mm² | [[Bemessungswert der Streckgrenze]] |
| $N_{Ed}$ | – | kN | Zwischenwert |
| $A$ | – | mm² | Zwischenwert |
| $M_{Ed}$ | – | kNm | Zwischenwert |
| $W_{el,y}$ | – | cm³ | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  \eta_{x,1} &= \min\left[\frac{1}{f_{yd,\text{S355}}} \cdot \left(\frac{N_{Ed}}{A} + \frac{M_{Ed}}{W_{el,y}}\right);\ 1\right] \\
  &= \min\left[\frac{1}{338\,\mathrm{N}/\mathrm{mm}^{2}} \cdot \left(\frac{1140\,\mathrm{kN}}{10603\,\mathrm{mm}^{2}} + \frac{0\,\mathrm{kNm}}{939\,\mathrm{cm}^{3}}\right);\ 1\right] \\
  &= 0.318
\end{aligned}
$$

## Gebraucht von

- [[Fliessmoment eines Stegs]]

## Im Code

- [[opencivil.verbindungen.nachweise_einleitung#_laengs_schreiben|_laengs_schreiben]]

## Themen

- [[Biegung des Stegs]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein Steg, der längs schon gespannt ist, hat für die Biegung quer dazu weniger
übrig. Hier zählen N und M mit ihren Beträgen zusammen, auch wenn sie sich an
einer Stelle aufheben.
