---
erzeugt: 3d2a404d86bf
art: formel
tags: [formel]
normstelle: "SN EN 1992-4, 7.2.1.4, aus zweiter Hand"
---
> [!info] Normstelle
> SN EN 1992-4, 7.2.1.4, aus zweiter Hand

*In der Herleitung: «Beiwert für einen nahen Rand»*

$$
\psi_s = \min\left[0.7 + 0.3 \cdot \frac{c}{1.5 \cdot h_{ef}};\ 1\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $c$ | – | mm | Zwischenwert |
| $h_{ef}$ | – | mm | [[Wirksame Tiefe eines Kopfbolzens]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\psi_s = \min\left[0.7 + 0.3 \cdot \frac{c}{1.5 \cdot h_{ef}};\ 1\right] = \min\left[0.7 + 0.3 \cdot \frac{1500\,\mathrm{mm}}{1.5 \cdot 140\,\mathrm{mm}};\ 1\right] = 1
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

Nahe an einem Rand ist der Kegel nicht nur kleiner, die Spannung verteilt sich
auch ungleich um den Kopf. Ab einem Rand von 1.5 · h_ef ist er ungestört.
