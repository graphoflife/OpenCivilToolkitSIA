---
erzeugt: cb74801a1a7d
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Reibung unter der Fussplatte, mit dem Druck dieser Kombination»*

$$
V_{Rd} = \mu \cdot N_{Ed}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\mu$ | Reibbeiwert zwischen Fussplatte und Mörtel | – | Vorgabe |
| $N_{Ed}$ | – | kN | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
V_{Rd} = \mu \cdot N_{Ed} = 0.2 \cdot 1100\,\mathrm{kN} = 220\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_fuss#Fussschub|Fussschub._reibung]]

## Themen

- [[Querkraft am Fuss]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Reibung gibt es nur, wo etwas drückt. Darum zählt der Druck derselben
Kombination, nicht der grösste aller. Einen Reibbeiwert für Stahl auf Mörtel
nennen SIA 262 und SIA 263 nicht ([[Annahmen]]).
