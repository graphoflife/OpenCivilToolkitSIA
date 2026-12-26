---
erzeugt: 43cd3ab8e88a
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 4.5.1.3, (7)"
---
> [!info] Normstelle
> SIA 263:2013, 4.5.1.3, (7)

*In der Herleitung: «Druckspannung, bei der es knickt»*

$$
\sigma_{L,Rd} = \chi_{L} \cdot f_{yd}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\chi_{L}$ | – | – | Zwischenwert |
| $f_{yd}$ | Bemessungswert der Streckgrenze | N/mm² | [[Bemessungswert der Streckgrenze]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\sigma_{L,Rd} = \chi_{L} \cdot f_{yd} = 0.929 \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 314\,\mathrm{N}/\mathrm{mm}^{2}
$$

## Gebraucht von

- [[Druck und Biegung quer in einem Blech]]

## Im Code

- [[opencivil.verbindungen.mittel.blechknicken#knickspannung_schreiben|knickspannung_schreiben]]

## Themen

- [[Druck in den Laschen]]
- [[Knicken der Bleche]]
- [[Knicken des Knotenblechs]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Wie bei einem Druckstab: die Streckgrenze mal die Abminderung χ, für ein
Rechteck nach der Kurve c. Ab 10 mm Dicke bleibt χ bei üblichen Abständen über
0.9; dünne Bleche über einer weiten Lücke verlieren mehr.
