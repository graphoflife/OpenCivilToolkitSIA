---
erzeugt: 54b830748f17
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Moment am Ende der Ausklinkung»*

$$
M_{Ed} = V_{Ed} \cdot l_M
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $V_{Ed}$ | – | kN | Zwischenwert |
| $l_M$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
M_{Ed} = V_{Ed} \cdot l_M = 80\,\mathrm{kN} \cdot 85\,\mathrm{mm} = 6.8\,\mathrm{kNm}
$$

## Gebraucht von

- [[Normalspannung an der Ausklinkung]]

## Im Code

- [[opencivil.verbindungen.nachweise#Ausklinkung.fall|Ausklinkung.fall]]

## Themen

- [[Träger an der Ausklinkung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Auflagerkraft greift am tragenden Bauteil an, das Ende der Ausklinkung liegt
daneben. Auf diesem Weg wächst das Moment von null an: je länger die
Ausklinkung, desto grösser. Eine Normalkraft läuft in der Achse des vollen
Trägers; der Schwerpunkt des Rests liegt daneben, und das gibt noch ein Moment.
Beide sind ohne Vorzeichen zusammengezählt.
