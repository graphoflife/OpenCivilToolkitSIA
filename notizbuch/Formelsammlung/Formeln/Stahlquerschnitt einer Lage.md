---
erzeugt: da6742b14748
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Stäbe einer Lage im Streifen»*

$$
A_{s,1} = \frac{\pi \cdot \varnothing^{2}}{4} \cdot \frac{b}{s}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\varnothing$ | Durchmesser der Stäbe durch die Fuge | mm | Vorgabe |
| $b$ | Breite des Streifens, für den die Kräfte gelten | mm | Vorgabe |
| $s$ | Abstand der Stäbe von Achse zu Achse | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
A_{s,1} = \frac{\pi \cdot \varnothing^{2}}{4} \cdot \frac{b}{s} = \frac{\pi \cdot \left(12\,\mathrm{mm}\right)^{2}}{4} \cdot \frac{1000\,\mathrm{mm}}{150\,\mathrm{mm}} = 754\,\mathrm{mm}^{2}
$$

## Gebraucht von

- [[Stahlquerschnitt zweier Lagen]]
- [[Zug einer Lage neben der gedrückten Zone]]
- [[Zugwiderstand einer Lage in einer Fuge]]

## Im Code

- [[opencivil.verbindungen.nachweise_fuge#lage_schreiben|lage_schreiben]]

## Themen

- [[Normalkraft und Moment in der Fuge]]
- [[Schub in der Fuge]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Fläche eines Stabs, mal so viele Stäbe, wie im Streifen stehen. Das darf eine
gebrochene Zahl sein: bei 1000 mm und 150 mm Abstand sind es 6.67.
