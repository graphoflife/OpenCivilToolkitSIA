---
erzeugt: 594ce7570294
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Querkraft durch den Schnitt: die Pressung unter der Sohle ausserhalb»*

$$
V_{d,red} = V_d - \Delta V_d
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $V_d$ | – | kN | Zwischenwert |
| $\Delta V_d$ | – | kN | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
V_{d,red} = V_d - \Delta V_d = 1000\,\mathrm{kN} - 795.3\,\mathrm{kN} = 204.7\,\mathrm{kN}
$$

## Im Code

- [[opencivil.fundament.durchstanzen#DurchstanzenPlatte.ein_teil|DurchstanzenPlatte.ein_teil]]

## Themen

- [[Durchstanzen der Bodenplatte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Um die Vertiefung herum kann die dünnere Bodenplatte durchstanzen: die
Vertiefung stützt sie wie ein verstärkter Stützenkopf, nur kommt die Last
von unten. Der Nachweisschnitt liegt $0.5 \cdot d_v$ der Platte innerhalb
der einspringenden Ecke, wo die Unterseite der Platte auf die Seite der
Vertiefung trifft (SIA 262:2025, 4.3.6.2.7, Figur 24c).

Die ganze Last der Stütze steht auf der Sohle der Vertiefung. Was der
Boden innerhalb des Schnitts gegen die Sohle drückt, $\Delta V_d$, geht
direkt in die Vertiefung und belastet den Schnitt nicht; durch ihn muss nur
die Pressung unter der Sohle ausserhalb. Im Beispiel, einer Vertiefung von
2.2 × 2.2 m mit senkrechten Seiten, liegt der Schnitt 119 mm innerhalb ihres
Rands: von den 1000 kN der Stütze drücken 795.3 kN innerhalb, und 204.7 kN
gehen durch den Schnitt. Umschliesst der Schnitt die ganze Sohle, wie bei
schrägen Seiten oft, bleibt keine Querkraft.
