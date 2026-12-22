---
erzeugt: 582a1b2fe377
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

$$
a_{s,W,h} = \frac{\pi \cdot \varnothing_{W,h}^{2}}{4 \cdot s_{W,h}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\varnothing_{W,h}$ | Durchmesser der Bewehrung in der Wand hinten | mm | Vorgabe |
| $s_{W,h}$ | Teilung der Bewehrung in der Wand hinten | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
a_{s,W,h} = \frac{\pi \cdot \varnothing_{W,h}^{2}}{4 \cdot s_{W,h}} = \frac{\pi \cdot \left(18\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1696\,\mathrm{mm}^{2}/\mathrm{m}
$$

## Gebraucht von

- [[Bewehrung über die Breite]]
- [[Kraft der Bewehrung]]
- [[Zugkraft der Bewehrung]]

## Im Code

- [[opencivil.fundament.gemeinsam#bewehrung_je_meter|bewehrung_je_meter]]

## Themen

- [[Biegung]]
- [[Sprödes Versagen]]
- [[Mindestbewehrung gegen Risse]]
- [[Fundament]]
- [[Obere Bewehrung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Liegen Stäbe vom Durchmesser $\varnothing$ im Abstand $s$, liegen auf einem
Meter Breite $1/s$ Stäbe mit je $\pi \cdot \varnothing^2/4$ Fläche. Mit
$\varnothing = 16$ mm alle 150 mm sind das 1340 mm²/m. Über die Breite der
Sohle gibt diese Zahl die Zugkraft der Biegung
([[Bewehrung über die Breite]]), je Meter die [[Kraft der Bewehrung]] gegen
Risse. Liegt in einer Richtung weniger als ein Fünftel der anderen, sagt es
ein Hinweis.

Das Werkzeug nimmt an, dass jede Lage mit einem Durchmesser und einer Teilung
über die ganze Breite durchläuft – nach Vorgabe, nicht nachgeschlagen. Oben,
wo es eine Bewehrung gibt, liegt sie in beiden Richtungen gleich.
