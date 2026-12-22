---
erzeugt: 16a2de3176ab
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.4.2.3.7"
---
> [!info] Normstelle
> SIA 262:2025, 4.4.2.3.7

*In der Herleitung: «Rissaktive Dicke, höchstens 0.5 m»*

$$
h_{eff} = \min\left[d_u;\ 0.5\,\mathrm{m}\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $d_u$ | Dicke der Wand unten, an der Fussplatte | m | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
h_{eff} = \min\left[d_u;\ 0.5\,\mathrm{m}\right] = \min\left[0.3\,\mathrm{m};\ 0.5\,\mathrm{m}\right] = 0.3\,\mathrm{m}
$$

## Gebraucht von

- [[Beiwert für die Dicke]]
- [[Risskraft]]

## Im Code

- [[opencivil.fundament.konstruktiv#risskraft_schreiben|risskraft_schreiben]]

## Themen

- [[Mindestbewehrung gegen Risse]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Schwindet das Fundament oder kühlt es nach dem Betonieren ab, hält der
Boden es fest: es entsteht Zwang, ein Zug über die ganze Dicke. Reisst der
Beton, gibt er die Kraft, die er bis dahin trug, an die Bewehrung ab. Bei
massigen Bauteilen zählt dafür nicht der ganze Querschnitt, sondern je
gezogenem Rand eine Zone von höchstens 250 mm (SIA 262:2025, 4.4.2.3.7).
Für beide Ränder zusammen ist $h_{eff}$ darum höchstens 0.5 m.

Im Beispiel ist das Fundament 0.6 m hoch; es zählen 0.5 m. Mit $h_{eff}$
rechnen der [[Beiwert für die Dicke]] und die [[Risskraft]].
