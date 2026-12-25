---
erzeugt: 30c6f3a81a6d
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Lichter Abstand der Stäbe»*

$$
c_s = \frac{b - 2 \cdot c - n \cdot \varnothing}{n - 1}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b$ | Breite der Konsole | mm | Vorgabe |
| $c$ | Überdeckung des Zugbands, oben, zur Seite und vorn | mm | Vorgabe |
| $n$ | Stäbe des Zugbands | – | Vorgabe |
| $\varnothing$ | Durchmesser der Stäbe des Zugbands | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
c_s = \frac{b - 2 \cdot c - n \cdot \varnothing}{n - 1} = \frac{300\,\mathrm{mm} - 2 \cdot 35\,\mathrm{mm} - 4 \cdot 14\,\mathrm{mm}}{4 - 1} = 58\,\mathrm{mm}
$$

## Gebraucht von

- [[Rechnerische Überdeckung für die Verankerung]]

## Im Code

- [[opencivil.verbindungen.nachweise_ausklinkung#Laengslaenge.vergleich|Laengslaenge.vergleich]]
- [[opencivil.verbindungen.nachweise_stabwerk#Zugbandlaenge.im_stabwerk|Zugbandlaenge.im_stabwerk]]

## Themen

- [[Verankerung des Zugbands]]
- [[Verankerung der Stäbe unten]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Beton muss zwischen den Stäben durchfliessen und sie umhüllen. Der halbe
Abstand begrenzt auch die Überdeckung, die bei der Verankerung zählt.
