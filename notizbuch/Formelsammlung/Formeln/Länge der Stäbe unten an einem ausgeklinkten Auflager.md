---
erzeugt: f4a903d21b1e
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Von der Stirne bis hinter die Aufhängung»*

$$
l_u = 2 \cdot e_h - c
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $e_h$ | – | mm | Zwischenwert |
| $c$ | Überdeckung aller Stäbe | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
l_u = 2 \cdot e_h - c = 2 \cdot 115\,\mathrm{mm} - 35\,\mathrm{mm} = 195\,\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_ausklinkung#Laengslaenge.vergleich|Laengslaenge.vergleich]]

## Themen

- [[Verankerung der Stäbe unten]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Stäbe unten im Träger müssen ihre Kraft dort abgeben, wo die Bügel der
Aufhängung stehen. Gemessen wird von der Stirne bis so weit hinter den letzten
Bügel, wie der erste vor ihm steht: das ist 2 · e_h, weniger die Überdeckung an
der Stirne.
