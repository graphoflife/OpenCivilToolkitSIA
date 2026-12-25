---
erzeugt: 388ce2b1412c
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «So hoch drückt sie am anderen Ende waagrecht»*

$$
y = d - \sqrt{\left(d\right)^{2} - \frac{2 \cdot F_{Ed} \cdot a}{b \cdot f_{c,S}}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $d$ | – | mm | Zwischenwert |
| $F_{Ed}$ | – | kN | Zwischenwert |
| $a$ | – | mm | [[Hebelarm der Last auf einer Konsole]], [[Hebelarm an einem ausgeklinkten Auflager]] |
| $b$ | Breite der Konsole | mm | Vorgabe |
| $f_{c,S}$ | – | N/mm² | [[Druckfestigkeit einer Strebe]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  y &= d - \sqrt{\left(d\right)^{2} - \frac{2 \cdot F_{Ed} \cdot a}{b \cdot f_{c,S}}} \\
  &= 358\,\mathrm{mm} - \sqrt{\left(358\,\mathrm{mm}\right)^{2} - \frac{2 \cdot 250\,\mathrm{kN} \cdot 196.3\,\mathrm{mm}}{300\,\mathrm{mm} \cdot 11\,\mathrm{N}/\mathrm{mm}^{2}}} \\
  &= 44.3\,\mathrm{mm}
\end{aligned}
$$

## Gebraucht von

- [[Hebelarm der inneren Kräfte eines Stabwerks]]

## Im Code

- [[opencivil.verbindungen.nachweise_stabwerk#gleichgewicht_schreiben|gleichgewicht_schreiben]]

## Themen

- [[Schräge Strebe]]
- [[Zugband]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Momente um die Mitte des unteren Knotens müssen aufgehen: F · a = b · y ·
f_c · (d − y/2). Daraus folgt y, wie bei einem gebogenen Querschnitt die Höhe
der Druckzone. Wird der Ausdruck unter der Wurzel negativ, gibt es kein
Gleichgewicht: die Konsole ist zu niedrig oder zu schmal, und kein Zugband
hilft.
