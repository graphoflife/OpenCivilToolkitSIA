---
erzeugt: 4486b8ecef97
art: formel
tags: [formel]
normstelle: ["SIA 263:2013, 6.6.3.1", "nach Vorgabe"]
---
> [!info] Normstellen
> SIA 263:2013, 6.6.3.1 · nach Vorgabe

*In der Herleitung: «Anteil längs des Stabs, aus N und M»*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $N_{Ed}$ | – | kN | Zwischenwert |
| $n$ | – | – | Zwischenwert |
| $M_{Ed}$ | – | kNm | Zwischenwert |
| $r_z$ | – | mm | Zwischenwert |
| $\Sigma r^{2}$ | – | mm² | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{3} + \frac{5\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 41.7\,\mathrm{kN}
$$

## Gebraucht von

- [[Kraft einer Schraube]]
- [[Lochleibung unter schräger Kraft]]
- [[Winkel zwischen Kraft und Faser]]

## Im Code

- [[opencivil.verbindungen.nachweise#schraubenkraft_schreiben|schraubenkraft_schreiben]]

## Themen

- [[Abscheren der Schrauben]]
- [[Lochleibung]]
- [[Stabdübel im Holz]]
- [[Bolzen im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Das Blech gilt als starr, die Schrauben als gleich weich: dreht es sich um den
Schwerpunkt des Bilds, bekommt jede Schraube eine Kraft senkrecht zu ihrem
Abstand $r$ und so gross wie er. $\Sigma r^2$ ist, was beim Querschnitt das
Trägheitsmoment ist. Die Norm verlangt nur Gleichgewicht; diese Verteilung ist
die übliche ([[Annahmen]]).
