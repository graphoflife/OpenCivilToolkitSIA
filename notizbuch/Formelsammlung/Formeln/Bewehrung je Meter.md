---
erzeugt: aba88f02bc9a
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

$$
a_{sx} = \frac{\pi \cdot \varnothing_x^{2}}{4 \cdot s_x}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\varnothing_x$ | Durchmesser der Bewehrung unten in x | mm | Vorgabe |
| $s_x$ | Teilung der Bewehrung unten in x | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
a_{sx} = \frac{\pi \cdot \varnothing_x^{2}}{4 \cdot s_x} = \frac{\pi \cdot \left(16\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1340\,\mathrm{mm}^{2}/\mathrm{m}
$$

## Gebraucht von

- [[Bewehrung über die Breite]]
- [[Kraft der Bewehrung]]

## Im Code

- [[opencivil.fundament.gemeinsam#bewehrung_je_meter|bewehrung_je_meter]]

## Themen

- [[Fundament]]
- [[Biegung]]
- [[Obere Bewehrung]]
- [[Sprödes Versagen]]
- [[Mindestbewehrung gegen Risse]]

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
