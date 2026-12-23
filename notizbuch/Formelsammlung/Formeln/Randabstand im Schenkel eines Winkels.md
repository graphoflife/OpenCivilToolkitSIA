---
erzeugt: 0e2774710003
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Randabstand im Schenkel am Trägersteg»*

$$
e_S = b_1 - w_1
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b_1$ | – | mm | Zwischenwert |
| $w_1$ | Vom Rücken des Winkels zu den Schrauben im Trägersteg | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
e_S = b_1 - w_1 = 100\,\mathrm{mm} - 55\,\mathrm{mm} = 45\,\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.arten.winkelanschluss#Winkelanschluss.form_schreiben|Winkelanschluss.form_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Was vom Schenkel hinter den Schrauben übrig bleibt. Je weiter die Schrauben vom
Rücken weg sitzen, desto kleiner wird dieser Rand: Platz für die Mutter und Rand
im Schenkel streiten sich um dieselbe Breite.
