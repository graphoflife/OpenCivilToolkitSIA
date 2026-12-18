---
erzeugt: 6507f111b4a7
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 5.5.3.1"
---
> [!info] Normstelle
> SIA 262:2025, 5.5.3.1

*In der Herleitung: «Grösster Abstand der Stäbe»*

$$
s_{max} = \min\left[1.2 \cdot h;\ 300\,\mathrm{mm}\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $h$ | Höhe des Fundaments an der Stütze oder Wand | m | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
s_{max} = \min\left[1.2 \cdot h;\ 300\,\mathrm{mm}\right] = \min\left[1.2 \cdot 0.6\,\mathrm{m};\ 300\,\mathrm{mm}\right] = 300\,\mathrm{mm}
$$

## Im Code

- [[opencivil.fundament.konstruktiv#Stababstand.ein_teil|Stababstand.ein_teil]]

## Themen

- [[Stababstand]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Liegen die Stäbe zu weit auseinander, wirkt die Bewehrung nicht mehr wie eine
gleichmässige Lage: zwischen den Stäben öffnen sich breitere Risse, und die
Kraft verteilt sich schlecht. Das Werkzeug wendet darum die Regel der Platten
auch auf das Fundament an, in jeder Lage: höchstens $1.2 \cdot h$ und
höchstens 300 mm (SIA 262:2025, 5.5.3.1). Gerechnet wird mit der Höhe $h$ an
der Stütze; im Beispiel ist $1.2 \cdot 0.6\,\mathrm{m} = 0.72\,\mathrm{m}$,
also gelten die 300 mm.

Ab einer Höhe von 250 mm sind immer die 300 mm massgebend – bei Fundamenten
fast stets.
