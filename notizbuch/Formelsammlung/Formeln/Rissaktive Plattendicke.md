---
erzeugt: 39890dabf653
art: formel
tags: [formel]
normstelle: ["SIA 262:2025, 4.4.2.3.7", "SIA 262:2025, 4.4.1.3"]
---
> [!info] Normstellen
> SIA 262:2025, 4.4.2.3.7 · SIA 262:2025, 4.4.1.3

*In der Herleitung: «Rissaktive Plattendicke»*

$$
h_{eff} = \min\left[500\,\mathrm{mm};\ h\right]
$$

*In der Herleitung: «Rissaktive Plattendicke»*

$$
h_{eff} = h
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $h$ | Plattendicke | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
h_{eff} = \min\left[500\,\mathrm{mm};\ h\right] = \min\left[500\,\mathrm{mm};\ 300\,\mathrm{mm}\right] = 300\,\mathrm{mm}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
h_{eff} = h = 300\,\mathrm{mm}
$$

## Gebraucht von

- [[Beiwert für die Dicke]]
- [[Risskraft der gezogenen Querschnittshälfte]]

## Im Code

- [[opencivil.nachweis.mindestbewehrung#protokoll_rissnormalkraft|protokoll_rissnormalkraft]]

## Themen

- [[Zwängung auf Normalkraft]]
- [[Sprödes Versagen unter Zug]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Dicke, über die eine Zwängung den Querschnitt reissen lässt. Ist die
Begrenzung eingeschaltet, zählt höchstens 500 mm: bei massigen Bauteilen
wirkt je gezogenem Rand nur eine Zone von 250 mm mit, und $k_t$ gilt für
500 mm (SIA 262, 4.4.2.3.7). Unter Zug sind beide Ränder der Platte
gezogen, zusammen 500 mm. Ohne Begrenzung zählt die ganze Dicke, und so
rechnet immer das [[Sprödes Versagen unter Zug|spröde Versagen unter Zug]]:
die Begrenzung gehört zur Rissbreite.
