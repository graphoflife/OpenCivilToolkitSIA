---
erzeugt: 36ec28b1a5da
art: formel
tags: [formel]
normstelle: "SN EN 1992-4, 7.2.1.4, aus zweiter Hand"
---
> [!info] Normstelle
> SN EN 1992-4, 7.2.1.4, aus zweiter Hand

*In der Herleitung: «Beiwert für kurze Bolzen in dichter Bewehrung»*

$$
\psi_{re} = \min\left[0.5 + \frac{h_{ef}}{200\,\mathrm{mm}};\ 1\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $h_{ef}$ | – | mm | [[Wirksame Tiefe eines Kopfbolzens]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\psi_{re} = \min\left[0.5 + \frac{h_{ef}}{200\,\mathrm{mm}};\ 1\right] = \min\left[0.5 + \frac{140\,\mathrm{mm}}{200\,\mathrm{mm}};\ 1\right] = 1
$$

## Gebraucht von

- [[Betonausbruch mehrerer Kopfbolzen]]
- [[Rückwärtiger Betonausbruch von Kopfbolzen]]

## Im Code

- [[opencivil.verbindungen.mittel.kopfbolzen#kegel_schreiben|kegel_schreiben]]

## Themen

- [[Beton auf Zug]]
- [[Beton auf Schub]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Bei kurzen Bolzen steckt der Kegel in der Überdeckung, und eine dichte Bewehrung
zerteilt sie. Ab 100 mm Tiefe spielt das keine Rolle mehr. Gerechnet ist immer
mit dichter Bewehrung.
