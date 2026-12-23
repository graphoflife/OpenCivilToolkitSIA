---
erzeugt: e3d43fc4de6e
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Randabstand im Trägersteg, bis zu seinem Ende»*

$$
e_T = w_1 - g
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $w_1$ | Vom Rücken des Winkels zu den Schrauben im Trägersteg | mm | Vorgabe |
| $g$ | Spalt zwischen dem Träger und dem tragenden Bauteil | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
e_T = w_1 - g = 55\,\mathrm{mm} - 10\,\mathrm{mm} = 45\,\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.arten.winkelanschluss#Winkelanschluss.form_schreiben|Winkelanschluss.form_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Das Wurzelmass zählt ab dem Rücken des Winkels, und der liegt am tragenden
Bauteil. Der Steg des Trägers beginnt erst hinter dem Spalt: um ihn ist der Rand
im Steg kürzer. Ein grosser Spalt kostet darum Widerstand auf Lochleibung.
