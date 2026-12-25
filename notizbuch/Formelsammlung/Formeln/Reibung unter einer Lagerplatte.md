---
erzeugt: 955e7e99dc38
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Reibung unter der Lagerplatte, mit der Auflagerkraft dieser Kombination»*

$$
H_{Rd} = \mu \cdot A_{Ed}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\mu$ | Reibbeiwert zwischen Lagerplatte und Mörtel | – | Vorgabe |
| $A_{Ed}$ | – | kN | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
H_{Rd} = \mu \cdot A_{Ed} = 0.2 \cdot 100\,\mathrm{kN} = 20\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_auflager#Auflagerreibung.fall|Auflagerreibung.fall]]

## Themen

- [[Kraft längs des Trägers]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Reibung gibt es nur, solange die Auflagerkraft drückt, darum mit derselben
Kombination und nicht mit der grössten. Der Reibbeiwert ist eine Eingabe.
