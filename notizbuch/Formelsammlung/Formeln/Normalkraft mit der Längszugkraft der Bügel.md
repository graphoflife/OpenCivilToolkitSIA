---
erzeugt: b38b5bbb26f3
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.3.3.4.11, (51)"
---
> [!info] Normstelle
> SIA 262:2025, 4.3.3.4.11, (51)

*In der Herleitung: «Normalkraft mit der Längszugkraft aus der Querkraft»*

$$
N_{Ed,V} = N_{Ed} + \Delta N
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $N_{Ed}$ | – | kN | Zwischenwert |
| $\Delta N$ | Längszugkraft aus der Querkraft – Feld | kN | [[Längszugkraft über die Breite]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
N_{Ed,V} = N_{Ed} + \Delta N = 0\,\mathrm{kN} + 138.6\,\mathrm{kN} = 138.6\,\mathrm{kN}
$$

## Im Code

- [[opencivil.nachweis.biegung_normalkraft#BiegungNormalkraft|BiegungNormalkraft._protokoll_kombination]]

## Themen

- [[Biegung und Normalkraft]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Trägt die Platte ihre Querkraft mit Bügeln, wird Biegung und Normalkraft
nicht mit $N_{Ed}$ allein nachgewiesen, sondern samt dem Zug, mit dem das
Fachwerk an der Längsbewehrung zieht: [[Längszugkraft über die Breite]].
Druck ist negativ; der Zug baut ihn ab.

Mit mehr Zug bleibt von der Bewehrung weniger für das Moment. Startplatte
mit Bügeln ⌀ 10 im Raster 200/200, über der Stütze M_Ed = -50 kNm und
V_Ed = 120 kN/m: ohne den Zug trägt sie 78.3 kNm, mit 208 kN Zug noch
56.6 kNm. Der Erfüllungsgrad fällt von 1.57 auf 1.13.

Ohne Bügel gibt es kein Fachwerk und keinen solchen Zug.
