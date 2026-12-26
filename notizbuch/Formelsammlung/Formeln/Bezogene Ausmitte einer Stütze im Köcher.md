---
erzeugt: 467a09f78462
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Ausmitte der Last, bezogen auf die Höhe der Stütze»*

$$
\epsilon = \frac{M_{Ed}}{N_{Ed} \cdot h}
$$

*In der Herleitung: «Ausmitte der Last, bezogen auf die Höhe der Stütze»*

$$
\epsilon = 0
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $M_{Ed}$ | – | kNm | Zwischenwert |
| $N_{Ed}$ | – | kN | Zwischenwert |
| $h$ | Höhe der Stütze, in der Richtung der Querkraft | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\epsilon = \frac{M_{Ed}}{N_{Ed} \cdot h} = \frac{150\,\mathrm{kNm}}{600\,\mathrm{kN} \cdot 400\,\mathrm{mm}} = 0.625
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\epsilon = 0
$$

## Gebraucht von

- [[Beiwert der Tiefe einer Stütze im Köcher]]

## Im Code

- [[opencivil.verbindungen.nachweise_koecher#Einbindetiefe.fall|Einbindetiefe.fall]]

## Themen

- [[Tiefe der Stütze im Köcher]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Moment durch Normalkraft gibt den Abstand, in dem die Last neben der Achse
wirkt; geteilt durch die Höhe der Stütze wird er vergleichbar. Ohne Normalkraft
gibt es keine Ausmitte, und es zählt der grösste Beiwert.
