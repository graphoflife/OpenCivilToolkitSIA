---
erzeugt: c0bf86642c27
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 5.2.6.6"
---
> [!info] Normstelle
> SIA 262:2025, 5.2.6.6

*In der Herleitung: «Der Stahl könnte hier fliessen: der Stoss hält mehr als seine Fliessgrenze»*

$$
\sigma_{sd} = 1.2 \cdot f_{yd}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_{yd}$ | Bemessungswert der Fliessgrenze | N/mm² | [[Bemessungswert der Fliessgrenze]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\sigma_{sd} = 1.2 \cdot f_{yd} = 1.2 \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 522\,\mathrm{N}/\mathrm{mm}^{2}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_fuge#Stabverankerung|Stabverankerung._oben]]

## Themen

- [[Länge der Stäbe]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Fliesst der Stahl, so wird er dabei fester. Der Stoss darf nicht vorher nachgeben;
darum wird er für etwas mehr als die Fliessgrenze bemessen.
