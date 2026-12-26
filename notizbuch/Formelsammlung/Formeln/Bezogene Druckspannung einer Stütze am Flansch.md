---
erzeugt: 7c7d82869b08
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Druckspannung der Stütze in diesem Flansch, bezogen auf f\_yd»*

$$
\eta_{x,1} = \min\left[\max\left[\frac{1}{f_{yd}} \cdot \left(-\frac{N_{Ed}}{A} + \frac{M_{Ed}}{W_{el,y}}\right);\ 0\right];\ 1\right]
$$

*In der Herleitung: «Druckspannung der Stütze in diesem Flansch, bezogen auf f\_yd»*

$$
\eta_{x,1} = \min\left[\max\left[\frac{1}{f_{yd}} \cdot \left(-\frac{N_{Ed}}{A} - \frac{M_{Ed}}{W_{el,y}}\right);\ 0\right];\ 1\right]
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

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  \eta_{x,1} &= \min\left[\max\left[\frac{1}{f_{yd}} \cdot \left(-\frac{N_{Ed}}{A} + \frac{M_{Ed}}{W_{el,y}}\right);\ 0\right];\ 1\right] \\
  &= \min\left[\max\left[\frac{1}{338\,\mathrm{N}/\mathrm{mm}^{2}} \cdot \left(-\frac{-250\,\mathrm{kN}}{5386\,\mathrm{mm}^{2}} + \frac{0\,\mathrm{kNm}}{389\,\mathrm{cm}^{3}}\right);\ 0\right];\ 1\right] \\
  &= 0.137
\end{aligned}
$$

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  \eta_{x,1} &= \min\left[\max\left[\frac{1}{f_{yd}} \cdot \left(-\frac{N_{Ed}}{A} - \frac{M_{Ed}}{W_{el,y}}\right);\ 0\right];\ 1\right] \\
  &= \min\left[\max\left[\frac{1}{338\,\mathrm{N}/\mathrm{mm}^{2}} \cdot \left(-\frac{-430\,\mathrm{kN}}{5386\,\mathrm{mm}^{2}} - \frac{-53.1\,\mathrm{kNm}}{389\,\mathrm{cm}^{3}}\right);\ 0\right];\ 1\right] \\
  &= 0.64
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_einleitung#_laengs_schreiben|_laengs_schreiben]]

## Themen

- [[Steg hinter einem Blech]]
- [[Druck von beiden Seiten]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Steht die Stütze am Flansch schon unter Druck, weicht ihr Steg dort früher aus.
Gesucht wird der ungünstigste Schnitt neben dem Anschluss; zieht es am Flansch,
ist der Wert null.
