---
erzeugt: 59fee610accc
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Zug der stärker belasteten Lage: in der Fuge drückt nichts mehr»*

$$
Z_{Ed} = \frac{N_{Ed}}{2} + \frac{M_{Ed}}{2 \cdot z_s}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $N_{Ed}$ | – | kN | Zwischenwert |
| $M_{Ed}$ | – | kNm | Zwischenwert |
| $z_s$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
Z_{Ed} = \frac{N_{Ed}}{2} + \frac{M_{Ed}}{2 \cdot z_s} = \frac{100\,\mathrm{kN}}{2} + \frac{0\,\mathrm{kNm}}{2 \cdot 157\,\mathrm{mm}} = 50\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_fuge#Fugenmoment|Fugenmoment._zug]]

## Themen

- [[Normalkraft und Moment in der Fuge]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Zieht es so stark, dass nirgends mehr Druck bleibt, tragen nur die Stäbe. Den Zug
teilen sich beide Lagen, das Moment gibt der einen dazu und nimmt der anderen weg.
