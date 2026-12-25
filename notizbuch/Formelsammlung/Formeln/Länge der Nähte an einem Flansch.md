---
erzeugt: 9bf2ab2444e3
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 6.3.4"
---
> [!info] Normstelle
> SIA 263:2013, 6.3.4

*In der Herleitung: «Länge der beiden Nähte, aussen und innen am Flansch»*

$$
l_f = 2 \cdot b_f - t_w - 2 \cdot r
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b_f$ | – | mm | Zwischenwert |
| $t_w$ | – | mm | Zwischenwert |
| $r$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
l_f = 2 \cdot b_f - t_w - 2 \cdot r = 2 \cdot 106.5\,\mathrm{mm} - 7.1\,\mathrm{mm} - 2 \cdot 15\,\mathrm{mm} = 176\,\mathrm{mm}
$$

## Gebraucht von

- [[Kraft je Länge in gleichen Nähten]]

## Im Code

- [[opencivil.verbindungen.nachweise_knoten#Flanschnaht.am_knoten|Flanschnaht.am_knoten]]

## Themen

- [[Kehlnaht am Flansch]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Aussen läuft die Naht durch, innen fehlt sie beim Steg und seinen Ausrundungen.
Gezählt wird nur die Breite, auf der der Flansch mitträgt: weiter aussen kommt
keine Kraft an.
