---
erzeugt: 112bf625bd95
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Zug einer Ankerreihe: die Stütze zieht, und unter ihr drückt nichts»*

$$
T_{Ed} = \frac{N_{Ed}}{2} + \frac{M_{ges}}{2 \cdot z_t}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $N_{Ed}$ | – | kN | Zwischenwert |
| $M_{ges}$ | – | kNm | [[Moment unter einer Fussplatte mit Knagge]] |
| $z_t$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
T_{Ed} = \frac{N_{Ed}}{2} + \frac{M_{ges}}{2 \cdot z_t} = \frac{120\,\mathrm{kN}}{2} + \frac{5.8\,\mathrm{kNm}}{2 \cdot 150\,\mathrm{mm}} = 79.3\,\mathrm{kN}
$$

## Gebraucht von

- [[Moment in einer Fussplatte am Flansch]]
- [[Zug je Anker einer Reihe]]

## Im Code

- [[opencivil.verbindungen.nachweise_einspannung#zug_schreiben|zug_schreiben]]

## Themen

- [[Anker auf Zug]]
- [[Biegung der Fussplatte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Zieht die Stütze so stark, dass unter keinem Flansch mehr etwas drückt, ziehen
die Anker beider Seiten. Jede Seite trägt die halbe Zugkraft, und das Moment
verteilt sich auf den ganzen Abstand der beiden Reihen, $2 \cdot z_t$.
