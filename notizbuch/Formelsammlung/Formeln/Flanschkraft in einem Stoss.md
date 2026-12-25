---
erzeugt: 0d989ce9699f
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Kraft im gezogenen Flansch»*

$$
F_{f,Ed} = \frac{\left(1 - \kappa_M\right) \cdot M_{a,Ed}}{z}
$$

*In der Herleitung: «Kraft im gezogenen Flansch»*

$$
F_{f,Ed} = \frac{\left(1 - \kappa_M\right) \cdot M_{a,Ed}}{z} + \frac{\left(1 - \kappa_N\right) \cdot N_{Ed}}{2}
$$

*In der Herleitung: «Kraft im gedrückten Flansch»*

$$
F_{D,Ed} = \frac{\left(1 - \kappa_M\right) \cdot M_{Ed}}{z} - \frac{\left(1 - \kappa_N\right) \cdot N_{Ed}}{2}
$$

*In der Herleitung: «Kraft im gezogenen Flansch»*

$$
F_{f,Ed} = \frac{M_{a,Ed}}{z}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\kappa_M$ | – | – | Zwischenwert |
| $M_{a,Ed}$ | – | kNm | [[Moment am äussersten Loch eines Stosses]] |
| $z$ | – | mm | Zwischenwert |
| $\kappa_N$ | – | – | Zwischenwert |
| $N_{Ed}$ | – | kN | Zwischenwert |
| $M_{Ed}$ | – | kNm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
F_{f,Ed} = \frac{\left(1 - \kappa_M\right) \cdot M_{a,Ed}}{z} = \frac{\left(1 - 0.16\right) \cdot 79.9\,\mathrm{kNm}}{289.3\,\mathrm{mm}} = 232\,\mathrm{kN}
$$

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  F_{f,Ed} &= \frac{\left(1 - \kappa_M\right) \cdot M_{a,Ed}}{z} + \frac{\left(1 - \kappa_N\right) \cdot N_{Ed}}{2} \\
  &= \frac{\left(1 - 0.067\right) \cdot 18.2\,\mathrm{kNm}}{185\,\mathrm{mm}} + \frac{\left(1 - 0.203\right) \cdot 60\,\mathrm{kN}}{2} \\
  &= 115.7\,\mathrm{kN}
\end{aligned}
$$

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  F_{D,Ed} &= \frac{\left(1 - \kappa_M\right) \cdot M_{Ed}}{z} - \frac{\left(1 - \kappa_N\right) \cdot N_{Ed}}{2} \\
  &= \frac{\left(1 - 0.067\right) \cdot 15\,\mathrm{kNm}}{185\,\mathrm{mm}} - \frac{\left(1 - 0.203\right) \cdot 60\,\mathrm{kN}}{2} \\
  &= 51.7\,\mathrm{kN}
\end{aligned}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
F_{f,Ed} = \frac{M_{a,Ed}}{z} = \frac{475.6\,\mathrm{kNm}}{484\,\mathrm{mm}} = 982.7\,\mathrm{kN}
$$

## Gebraucht von

- [[Druckspannung in einer Lasche]]

## Im Code

- [[opencivil.verbindungen.nachweise_stoss#flanschkraft_schreiben|flanschkraft_schreiben]]

## Themen

- [[Zug im Flansch am Stoss]]
- [[Druck in den Laschen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Das Moment zerfällt in ein Kräftepaar: Zug im einen Flansch, Druck im anderen, z
auseinander. Der Steg nimmt davon den Teil κ_M, so viel, wie seiner Steifigkeit
entspricht; tragen nur die Flansche, fällt er weg.

Eine Normalkraft geht nach den Flächen: κ_N durch den Steg, der Rest je zur
Hälfte durch die Flansche. Auf der Zugseite zählt Zug dazu, auf der Druckseite
zieht er ab.
