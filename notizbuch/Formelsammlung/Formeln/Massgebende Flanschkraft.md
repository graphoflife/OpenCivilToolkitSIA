---
erzeugt: c0ea546b9d1c
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Der schwächere der beiden Flansche»*

$$
H_{Rd} = \min\left[H_{Z,Rd};\ H_{D,Rd}\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $H_{Z,Rd}$ | – | kN | Zwischenwert |
| $H_{D,Rd}$ | – | kN | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
H_{Rd} = \min\left[H_{Z,Rd};\ H_{D,Rd}\right] = \min\left[243.3\,\mathrm{kN};\ 199.8\,\mathrm{kN}\right] = 199.8\,\mathrm{kN}
$$

## Gebraucht von

- [[Biegewiderstand eines Rahmenknotens]]

## Im Code

- [[opencivil.verbindungen.nachweise_knoten#Knotenmoment.am_knoten|Knotenmoment.am_knoten]]

## Themen

- [[Biegung im Knoten]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

In beiden Flanschen wirkt dieselbe Kraft, einmal als Zug und einmal als Druck.
Gibt einer nach, ist Schluss.
