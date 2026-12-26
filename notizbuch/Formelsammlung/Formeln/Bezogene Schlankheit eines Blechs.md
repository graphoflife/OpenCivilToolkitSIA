---
erzeugt: 694fbb83cffc
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 4.5.1.3, (7)"
---
> [!info] Normstelle
> SIA 263:2013, 4.5.1.3, (7)

*In der Herleitung: «Bezogene Schlankheit des Blechs quer zu seiner Ebene»*

$$
\bar\lambda_{L} = \frac{\sqrt{12} \cdot L_K}{\pi \cdot t_{L}} \cdot \sqrt{\frac{f_y}{E_a}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $L_K$ | – | mm | Zwischenwert, [[Knicklänge eines Blechs am freien Knoten]], [[Knicklänge eines Knotenblechs]] |
| $t_{L}$ | – | mm | Zwischenwert |
| $f_y$ | Streckgrenze | N/mm² | Vorgabe |
| $E_a$ | Elastizitätsmodul des Baustahls | N/mm² | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\bar\lambda_{L} = \frac{\sqrt{12} \cdot L_K}{\pi \cdot t_{L}} \cdot \sqrt{\frac{f_y}{E_a}} = \frac{\sqrt{12} \cdot 90\,\mathrm{mm}}{\pi \cdot 12\,\mathrm{mm}} \cdot \sqrt{\frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{210000\,\mathrm{N}/\mathrm{mm}^{2}}} = 0.34
$$

## Im Code

- [[opencivil.verbindungen.mittel.blechknicken#knickspannung_schreiben|knickspannung_schreiben]]

## Themen

- [[Druck in den Laschen]]
- [[Knicken der Bleche]]
- [[Knicken des Knotenblechs]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein Streifen Blech zwischen zwei Halten kann wie ein Stab ausweichen, quer zu
seiner Ebene. Der Trägheitsradius eines Rechtecks ist t/√12: doppelte Dicke,
halbe Schlankheit.

Bei der Lasche eines Stosses ist die Knicklänge der ganze Abstand der Schrauben
beidseits der Fuge, als wären sie Gelenke; das liegt auf der sicheren Seite.
Beim Knotenblech ist es die [[Knicklänge eines Knotenblechs]].
