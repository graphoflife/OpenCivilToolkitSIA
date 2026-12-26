---
erzeugt: 80d319c12dab
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Zug der stärker gezogenen Reihe: unter der Platte drückt nichts»*

$$
T_{Ed} = \frac{N_{Ed}}{2} + \frac{M_{Ed}}{p}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $N_{Ed}$ | – | kN | Zwischenwert |
| $M_{Ed}$ | – | kNm | [[Moment an einer Ankerplatte]] |
| $p$ | Abstand der zwei Reihen | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
T_{Ed} = \frac{N_{Ed}}{2} + \frac{M_{Ed}}{p} = \frac{120\,\mathrm{kN}}{2} + \frac{0\,\mathrm{kNm}}{300\,\mathrm{mm}} = 60\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_ankerplatte#zug_ohne_druck_schreiben|zug_ohne_druck_schreiben]]

## Themen

- [[Druck unter der Ankerplatte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Überwiegt der Zug, liegt die Platte nirgends an. Jede Reihe trägt die Hälfte,
und das Moment gibt der einen dazu, was es der anderen nimmt.
