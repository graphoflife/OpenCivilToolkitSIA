---
erzeugt: 4673051cd230
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.4.2.3.7"
---
> [!info] Normstelle
> SIA 262:2025, 4.4.2.3.7

*In der Herleitung: «Risskraft der gezogenen Hälfte, je Meter»*

$$
n_r = \frac{h_{eff}}{2} \cdot f_{ct,eff}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $h_{eff}$ | – | m | [[Rissaktive Dicke]] |
| $f_{ct,eff}$ | – | N/mm² | [[Wirksame Zugfestigkeit]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
n_r = \frac{h_{eff}}{2} \cdot f_{ct,eff} = \frac{0.5\,\mathrm{m}}{2} \cdot 2.32\,\mathrm{N}/\mathrm{mm}^{2} = 580\,\mathrm{kN}/\mathrm{m}
$$

## Im Code

- [[opencivil.fundament.konstruktiv#Mindestbewehrung.ein_teil|Mindestbewehrung.ein_teil]]

## Themen

- [[Mindestbewehrung gegen Risse]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Kraft, die der Beton beim Reissen frei gibt, je Meter: die wirksame
Zugfestigkeit über die rissaktive Dicke. Unter Zwang zieht der ganze
Querschnitt, und jede Seite fängt die Hälfte auf, unten und, wo es sie
gibt, oben. Darum steht $h_{eff}/2$ in der Formel (SIA 262:2025, 4.4.2.3.7).
$f_{ct,eff}$ mindert hier $f_{ctm}$ mit $k_t$ für die ganze rissaktive
Dicke, nicht für ein Drittel wie unter Biegung ([[Wirksame Zugfestigkeit]]).

Im Beispiel: $0.25\,\mathrm{m} \cdot 2.32\,\mathrm{N/mm^2} = 580$ kN/m. Jede
Lage der Bewehrung muss das tragen, ohne ihre zulässige Spannung zu
überschreiten ([[Kraft der Bewehrung]]); sonst fliesst sie nach dem ersten
Riss, oder die Risse werden breiter als verlangt.
