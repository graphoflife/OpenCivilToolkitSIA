---
erzeugt: 6729c2b23231
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Querkraft durch den Schnitt: die Pressung ausserhalb»*

$$
V_{d,red} = q \cdot \left(A_E - A_u\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $q$ | – | kN/m² | [[Pressung über die Einzugsfläche]] |
| $A_E$ | Einzugsfläche der Bodenplatte | m² | Vorgabe |
| $A_u$ | – | m² | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
V_{d,red} = q \cdot \left(A_E - A_u\right) = 62.5\,\mathrm{kN}/\mathrm{m}^{2} \cdot \left(16\,\mathrm{m}^{2} - 5.875\,\mathrm{m}^{2}\right) = 632.8\,\mathrm{kN}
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

Was der Boden innerhalb des Schnitts, auf der Fläche $A_u$, gegen die
Platte drückt, geht direkt in die Vertiefung und belastet den Schnitt
nicht. Durch ihn muss nur die Pressung auf dem Rest der Einzugsfläche,
$q \cdot (A_E - A_u)$. Im Beispiel liegen 5.875 m² der 16 m² innerhalb: von
den 1000 kN der Stütze gehen 632.8 kN durch den Schnitt. Reicht der Schnitt
über die ganze Einzugsfläche, bleibt keine Querkraft.
