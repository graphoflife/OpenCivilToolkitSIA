---
erzeugt: 9c10c3c0fc7b
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Druckspannung in der Lasche»*

$$
\sigma_{L,Ed} = \frac{F_{D,Ed}}{t_{L} \cdot b_{L}}
$$

*In der Herleitung: «Druckspannung: aussen und innen je die halbe Kraft»*

$$
\sigma_{L,Ed} = \frac{F_{D,Ed}}{n_S \cdot t_{L} \cdot b_{L}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $F_{D,Ed}$ | – | kN | [[Flanschkraft in einem Stoss]] |
| $t_{L}$ | – | mm | Zwischenwert |
| $b_{L}$ | – | mm | Zwischenwert |
| $n_S$ | – | – | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\sigma_{L,Ed} = \frac{F_{D,Ed}}{t_{L} \cdot b_{L}} = \frac{203.2\,\mathrm{kN}}{12\,\mathrm{mm} \cdot 150\,\mathrm{mm}} = 112.9\,\mathrm{N}/\mathrm{mm}^{2}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\sigma_{L,Ed} = \frac{F_{D,Ed}}{n_S \cdot t_{L} \cdot b_{L}} = \frac{1134.1\,\mathrm{kN}}{2 \cdot 12\,\mathrm{mm} \cdot 300\,\mathrm{mm}} = 157.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_stoss#Laschendruck._am_flansch|Laschendruck._am_flansch]]

## Themen

- [[Druck in den Laschen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Kraft des gedrückten Flanschs geht durch die Laschen, weil sich die beiden
Stücke in der Fuge nicht berühren. Liegen auch innen Laschen, bekommt jede Seite
die Hälfte. Löcher zählen auf Druck nicht: die Schraube füllt sie.
