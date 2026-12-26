---
erzeugt: f9b767152509
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Querschnitt der Ringe, je ein Schenkel in jeder Längswand»*

$$
A_s = 2 \cdot n_o \cdot \frac{\pi \cdot \left(\varnothing_r\right)^{2}}{4}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $n_o$ | Liegende Ringe im oberen Drittel | – | Vorgabe |
| $\varnothing_r$ | Durchmesser der Ringe | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
A_s = 2 \cdot n_o \cdot \frac{\pi \cdot \left(\varnothing_r\right)^{2}}{4} = 2 \cdot 4 \cdot \frac{\pi \cdot \left(14\,\mathrm{mm}\right)^{2}}{4} = 1232\,\mathrm{mm}^{2}
$$

## Gebraucht von

- [[Zugwiderstand der Ringe eines Köchers]]

## Im Code

- [[opencivil.verbindungen.nachweise_koecher#staebe_schreiben|staebe_schreiben]]

## Themen

- [[Ringe oben im Köcher]]
- [[Ringe unten im Köcher]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Jeder Ring geht durch beide Längswände und hat in jeder einen Schenkel. Beide
ziehen in der Richtung der Kraft, darum zählt der Stab doppelt.
