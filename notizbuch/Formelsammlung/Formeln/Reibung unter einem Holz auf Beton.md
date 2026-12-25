---
erzeugt: e7dc090393dd
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Reibung mit dem Druck dieser Kombination»*

$$
V_{Rd} = \mu \cdot P_{Ed}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\mu$ | Reibbeiwert zwischen Holz oder Stahl und Mörtel | – | Vorgabe |
| $P_{Ed}$ | – | kN | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
V_{Rd} = \mu \cdot P_{Ed} = 0.2 \cdot 100\,\mathrm{kN} = 20\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_holzfuss#Verankerung|Verankerung._reibung]]

## Themen

- [[Querkraft und Abheben am Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Reibung gibt es nur, solange etwas drückt, und nur mit dem Druck derselben Kombination.
Der Wind, der schiebt, hebt oft auch ab: dann fehlt genau der Druck, den die Reibung
braucht.
