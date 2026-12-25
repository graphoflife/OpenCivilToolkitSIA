---
erzeugt: 9ac4d4366195
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Querschnitt der Bügel, je zwei Schenkel»*

$$
A_{s,h} = 2 \cdot n_h \cdot \frac{\pi \cdot \left(\varnothing_h\right)^{2}}{4}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $n_h$ | Bügel der Aufhängung | – | Vorgabe |
| $\varnothing_h$ | Durchmesser der Bügel | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
A_{s,h} = 2 \cdot n_h \cdot \frac{\pi \cdot \left(\varnothing_h\right)^{2}}{4} = 2 \cdot 4 \cdot \frac{\pi \cdot \left(10\,\mathrm{mm}\right)^{2}}{4} = 628\,\mathrm{mm}^{2}
$$

## Gebraucht von

- [[Widerstand einer Aufhängung]]

## Im Code

- [[opencivil.verbindungen.nachweise_ausklinkung#Aufhaengungszug.vergleich|Aufhaengungszug.vergleich]]

## Themen

- [[Aufhängebewehrung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Jeder Bügel hängt die Kraft mit zwei Schenkeln auf, darum zählt sein Querschnitt
doppelt.
