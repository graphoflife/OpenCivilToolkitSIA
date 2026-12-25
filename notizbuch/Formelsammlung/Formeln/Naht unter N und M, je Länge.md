---
erzeugt: 3bd1beb7bb7c
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Je Naht am äussersten Punkt, aus N und M»*

$$
q_{x,Ed} = \frac{N_{Ed}}{2 \cdot l_w} + \frac{6 \cdot M_{Ed}}{2 \cdot \left(l_w\right)^{2}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $N_{Ed}$ | – | kN | Zwischenwert |
| $l_w$ | – | mm | Zwischenwert |
| $M_{Ed}$ | – | kNm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
q_{x,Ed} = \frac{N_{Ed}}{2 \cdot l_w} + \frac{6 \cdot M_{Ed}}{2 \cdot \left(l_w\right)^{2}} = \frac{0\,\mathrm{kN}}{2 \cdot 200\,\mathrm{mm}} + \frac{6 \cdot 5\,\mathrm{kNm}}{2 \cdot \left(200\,\mathrm{mm}\right)^{2}} = 375\,\mathrm{N}/\mathrm{mm}
$$

## Gebraucht von

- [[Resultierende in einer Kehlnaht]]

## Im Code

- [[opencivil.verbindungen.nachweise#Kehlnaht.fall|Kehlnaht.fall]]

## Themen

- [[Kehlnaht]]
- [[Kehlnaht am Steg]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Beidseits des Blechs liegt eine Naht, jede bekommt die Hälfte. Aus dem Moment
wächst die Kraft je Länge linear bis zu den Enden, wie die Spannung in einem
Rechteck; das $6/l_w^2$ ist sein Widerstandsmoment für die Dicke 1.
