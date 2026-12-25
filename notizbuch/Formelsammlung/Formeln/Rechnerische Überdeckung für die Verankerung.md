---
erzeugt: 799179ba395a
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 5.2.5.3, (105)"
---
> [!info] Normstelle
> SIA 262:2025, 5.2.5.3, (105)

*In der Herleitung: «Rechnerische Überdeckung»*

$$
c_d = \min\left[0.5 \cdot c_s;\ c_x;\ c_y;\ 3.75 \cdot \varnothing_A\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $c_s$ | – | mm | [[Lichter Abstand zweier Stösse]], [[Lichter Abstand der Stäbe einer Lage]], [[Lichter Abstand der Stäbe eines Zugbands]], [[Lichter Abstand]] |
| $c_x$ | – | mm | Zwischenwert |
| $c_y$ | – | mm | Zwischenwert, [[Überdeckung unter der Lage]] |
| $\varnothing_A$ | Durchmesser des gerippten Stabs | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  c_d &= \min\left[0.5 \cdot c_s;\ c_x;\ c_y;\ 3.75 \cdot \varnothing_A\right] \\
  &= \min\left[0.5 \cdot 110\,\mathrm{mm};\ 590\,\mathrm{mm};\ 665\,\mathrm{mm};\ 3.75 \cdot 20\,\mathrm{mm}\right] \\
  &= 55\,\mathrm{mm}
\end{aligned}
$$

## Gebraucht von

- [[Verankerungslänge nach Näherungsstufe 2]]

## Im Code

- [[opencivil.nachweis.verankerung#schreiben|schreiben]]

## Themen

- [[Anker auf Zug]]
- [[Länge der Stäbe]]
- [[Verankerung des Zugbands]]
- [[Verankerung der Stäbe unten]]
- [[Fundament]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein Stab gibt seine Kraft über die Rippen an den Beton ab und drückt ihn
dabei ringsum auseinander. Wie gut der Beton dieses Spalten aufhält, sagt
$c_d$: die dünnste Schicht Beton um den Stab (SIA 262:2025, 5.2.5.3, (105)).
Zum Nachbarstab zählt der halbe lichte Abstand – die andere Hälfte gehört
dem Nachbarn –, zur Seite die Überdeckung des äussersten Stabs, nach unten
die Überdeckung unten. Mehr als $3.75 \cdot \varnothing$ zählt nicht.

Zum Nachbarstab zählt der
[[Lichter Abstand|lichte Abstand]] $c_s$ der Stäbe, im Beispiel 134 mm; zur
Seite die Überdeckung am Rand $c_R$, 50 mm, die das Werkzeug rundum gleich
annimmt, vor den Stabenden wie seitlich. Für die
obere der beiden unteren Lagen steht statt $c_u$ die
[[Überdeckung unter der Lage]]. Im Beispiel ist
$c_d = \min[67;\ 50;\ 50;\ 60] = 50$ mm.
