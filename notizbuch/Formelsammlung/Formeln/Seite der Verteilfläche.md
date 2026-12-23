---
erzeugt: 8d3ac662ba5e
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.2.1.11, Figur 15"
---
> [!info] Normstelle
> SIA 262:2025, 4.2.1.11, Figur 15

$$
a_1 = \min\left[L;\ H\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $L$ | Länge des Betons unter der Stütze, in der Richtung des Stegs | mm | Vorgabe |
| $H$ | Höhe des Betons unter der Stütze | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
a_1 = \min\left[L;\ H\right] = \min\left[1200\,\mathrm{mm};\ 500\,\mathrm{mm}\right] = 0.5\,\mathrm{m}
$$

## Im Code

- [[opencivil.nachweis.oertliche_pressung#beiwert_schreiben|beiwert_schreiben]]

## Themen

- [[Verbindungen]]
- [[Örtliche Pressung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Unter der Stütze darf der Beton mehr Druck tragen als $f_{cd}$, weil der
Beton ringsum die gedrückte Fläche seitlich hält. Wie viel mehr, hängt an
der Fläche $A_{c1}$, über die sich die Last im Fundament verteilen kann
(SIA 262:2025, 4.2.1.11, Figur 15). Ihre Seite $a_1$ ist höchstens die
Seite $a$ des Fundaments parallel zur Seite $a_0$ der Stütze und höchstens
die Höhe $h$: zum Ausbreiten braucht die Last Tiefe. Als $a$ gilt die
Richtung, in der das Fundament weniger über die Stütze vorsteht. Die
andere Seite wächst um dasselbe Mass, $b_1 = b_0 + a_1 - a_0$.

Im Beispiel begrenzt die Höhe: $a_1 = \min[2.2;\ 0.6] = 0.6$ m. Eine runde
Stütze wächst sinngemäss auf den Durchmesser $a_1$; unter einer Wand wächst
nur die Breite.
