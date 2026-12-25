---
erzeugt: ff32074cbae7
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
F_{f,Ed} = \frac{\left(1 - \kappa_M\right) \cdot M_{a,Ed}}{z} - \frac{\left(1 - \kappa_N\right) \cdot N_{Ed}}{2}
$$

*In der Herleitung: «Kraft im gezogenen Flansch»*

$$
F_{f,Ed} = \frac{\left(1 - \kappa_M\right) \cdot M_{a,Ed}}{z} + \frac{\left(1 - \kappa_N\right) \cdot N_{Ed}}{2}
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

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
F_{f,Ed} = \frac{\left(1 - \kappa_M\right) \cdot M_{a,Ed}}{z} = \frac{\left(1 - 0.16\right) \cdot 79.9\,\mathrm{kNm}}{289.3\,\mathrm{mm}} = 232\,\mathrm{kN}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  F_{f,Ed} &= \frac{\left(1 - \kappa_M\right) \cdot M_{a,Ed}}{z} - \frac{\left(1 - \kappa_N\right) \cdot N_{Ed}}{2} \\
  &= \frac{\left(1 - 0.068\right) \cdot 384\,\mathrm{kNm}}{281\,\mathrm{mm}} - \frac{\left(1 - 0.202\right) \cdot 100\,\mathrm{kN}}{2} \\
  &= 1233.4\,\mathrm{kN}
\end{aligned}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  F_{f,Ed} &= \frac{\left(1 - \kappa_M\right) \cdot M_{a,Ed}}{z} + \frac{\left(1 - \kappa_N\right) \cdot N_{Ed}}{2} \\
  &= \frac{\left(1 - 0.068\right) \cdot 34.5\,\mathrm{kNm}}{281\,\mathrm{mm}} + \frac{\left(1 - 0.202\right) \cdot 900\,\mathrm{kN}}{2} \\
  &= 473.6\,\mathrm{kN}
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
