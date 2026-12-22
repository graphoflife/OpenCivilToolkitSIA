---
erzeugt: d638cf3beacd
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.3.3.4.11, (51)"
---
> [!info] Normstelle
> SIA 262:2025, 4.3.3.4.11, (51)

*In der Herleitung: «Über die Breite ein Zug in der Achse – er zählt bei Biegung und Normalkraft mit»*

$$
\Delta N = F_{tVd} \cdot b
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $F_{tVd}$ | Längszugkraft aus der Querkraft | kN/m | [[Längszugkraft aus der Querkraft]] |
| $b$ | Betrachtete Breite (x) | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\Delta N = F_{tVd} \cdot b = 138.6\,\mathrm{kN}/\mathrm{m} \cdot 1000\,\mathrm{mm} = 138.6\,\mathrm{kN}
$$

## Gebraucht von

- [[Normalkraft mit der Längszugkraft der Bügel]]

## Im Code

- [[opencivil.nachweis.querkraft_buegel#QuerkraftMitBuegeln|QuerkraftMitBuegeln._protokoll_fall_buegel]]

## Themen

- [[Querkraft]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Querkraft der Platte gilt je Meter, Moment und Normalkraft gelten für
den betrachteten Streifen. Darum wird die
[[Längszugkraft aus der Querkraft]] mit der Breite b multipliziert, bevor sie
zur Normalkraft kommt.

Je die Hälfte zieht am Zug- und am Druckgurt. Zusammen ist das ein Zug
zwischen den Gurten; gerechnet wird er auf halber Höhe. Der Zuggurt bekommt
so etwas mehr als die Hälfte, denn er liegt näher an der Achse als der
Druckgurt. Das liegt auf der sicheren Seite.

V_Ed = 120 kN/m, Druckdiagonalen unter 30°, b = 1 m:
ΔN = 120 · 1.73 · 1 = 208 kN. Bei b = 500 mm sind es 104 kN.
