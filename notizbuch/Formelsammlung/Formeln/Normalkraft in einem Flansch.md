---
erzeugt: bb16bd8f2d37
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Die Hälfte der Normalkraft in jedem Flansch»*

$$
H_{Ed} = \frac{N_{Ed}}{2}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $N_{Ed}$ | – | kN | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
H_{Ed} = \frac{N_{Ed}}{2} = \frac{50\,\mathrm{kN}}{2} = 25\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_knoten#Knotenmoment._nur_N|Knotenmoment._nur_N]]

## Themen

- [[Biegung im Knoten]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Eine Normalkraft allein teilen sich die beiden Flansche. Der Steg trägt auch
etwas; ihn wegzulassen liegt auf der sicheren Seite.
