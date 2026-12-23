---
erzeugt: 68e2c456e633
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Moment am Ende der Ausklinkung»*

$$
M_{Ed} = V_{Ed} \cdot l_M
$$

*In der Herleitung: «Moment am Ende der Ausklinkung»*

$$
M_{Ed} = V_{Ed} \cdot l_M + N_{Ed} \cdot e_s
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $V_{Ed}$ | – | kN | Zwischenwert |
| $l_M$ | – | mm | Zwischenwert |
| $N_{Ed}$ | – | kN | Zwischenwert |
| $e_s$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
M_{Ed} = V_{Ed} \cdot l_M = 80\,\mathrm{kN} \cdot 85\,\mathrm{mm} = 6.8\,\mathrm{kNm}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
M_{Ed} = V_{Ed} \cdot l_M + N_{Ed} \cdot e_s = 60\,\mathrm{kN} \cdot 85\,\mathrm{mm} + 15\,\mathrm{kN} \cdot 76.5\,\mathrm{mm} = 6.25\,\mathrm{kNm}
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
