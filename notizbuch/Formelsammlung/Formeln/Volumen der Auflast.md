---
erzeugt: f268951ef0df
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Auflast über dem Fundament, ohne die Stütze»*

$$
V_A = h_A \cdot \left(A - A_c\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $h_A$ | Höhe der Auflast über dem Fundament | m | Vorgabe |
| $A$ | – | m² | [[Fläche der Sohle]] |
| $A_c$ | – | m² | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
V_A = h_A \cdot \left(A - A_c\right) = 0.6\,\mathrm{m} \cdot \left(5.72\,\mathrm{m}^{2} - 0.16\,\mathrm{m}^{2}\right) = 3.336\,\mathrm{m}^{3}
$$

## Gebraucht von

- [[Gewicht der Auflast]]

## Im Code

- [[opencivil.fundament.herleitung#gewicht_schreiben|gewicht_schreiben]]

## Themen

- [[Fundament]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Auf dem Fundament liegt meist etwas: Erde der Auffüllung oder ein
Bodenaufbau. Diese Auflast reicht $h_A$ über die Oberkante und bedeckt die
Oberseite des Fundaments, ohne die Fläche $A_c$ der Stütze oder Wand, die
durch sie hindurchgeht. Ihr Gewicht ([[Gewicht der Auflast]]) drückt
zusätzlich auf die Sohle: es hält das Fundament gegen Kippen und Abheben,
belastet aber auch den Boden.

Im Beispiel: $0.6\,\mathrm{m} \cdot (5.72 - 0.16)\,\mathrm{m^2} = 3.336$ m³,
mit 20 kN/m³ also 66.7 kN. Ist das Fundament oben breiter als unten, zählt
statt der Sohle $A$ die Fläche oben, $A_o$. Der Streifen rechnet je Meter,
mit der [[Querschnittsfläche der Auflast]].
Beim Anzug kommt dazu, was über der fallenden Oberseite bis zu ihrer Höhe
an der Stütze liegt.
