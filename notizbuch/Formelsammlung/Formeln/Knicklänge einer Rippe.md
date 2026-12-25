---
erzeugt: ebc96a9e15e5
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 4.6.5.2"
---
> [!info] Normstelle
> SIA 263:2013, 4.6.5.2

*In der Herleitung: «Knicklänge der Rippen»*

$$
L_K = 0.75 \cdot \left(h_{St} - t_{f,S}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $h_{St}$ | – | mm | Zwischenwert |
| $t_{f,S}$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
L_K = 0.75 \cdot \left(h_{St} - t_{f,S}\right) = 0.75 \cdot \left(190\,\mathrm{mm} - 10\,\mathrm{mm}\right) = 135\,\mathrm{mm}
$$

## Gebraucht von

- [[Bezogene Schlankheit eines Rippenpaars]]

## Im Code

- [[opencivil.verbindungen.arten.rahmenknoten#Rahmenknoten._druck_schreiben|Rahmenknoten._druck_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Rippe ist an beiden Flanschen angeschweisst und gibt ihre Kraft unterwegs
ab. Darum zählt sie kürzer, als sie ist, aber nie kürzer als drei Viertel der
Höhe.
