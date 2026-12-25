---
erzeugt: 986781350b4b
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 5.2.6.3"
---
> [!info] Normstelle
> SIA 262:2025, 5.2.6.3

*In der Herleitung: «Die Stäbe liegen auseinander: um ihren Achsabstand länger»*

$$
l_{sd,s} = l_{sd} + s_A + \varnothing_A
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $l_{sd}$ | – | mm | [[Stosslänge nach Näherungsstufe 2]] |
| $s_A$ | Lichter Abstand der Anker zu den Stäben im Fundament | mm | Vorgabe |
| $\varnothing_A$ | Durchmesser des gerippten Stabs | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
l_{sd,s} = l_{sd} + s_A + \varnothing_A = 808\,\mathrm{mm} + 60\,\mathrm{mm} + 20\,\mathrm{mm} = 888\,\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.mittel.anker#stoss_schreiben|stoss_schreiben]]

## Themen

- [[Anker auf Zug]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Liegen zwei gestossene Stäbe weiter als 50 mm oder viermal ihr Durchmesser
auseinander, geht die Kraft schräg durch den Beton zum anderen Stab. Dieser Weg
fehlt der Verankerung: der Stoss wird um den Abstand der beiden Achsen länger.
