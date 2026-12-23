---
erzeugt: 206228f611e5
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Von der Mitte des Trägerstegs zu den Schrauben am tragenden Bauteil»*

$$
z_2 = w_2 + \frac{t_w}{2}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $w_2$ | Vom Rücken des Winkels zu den Schrauben am tragenden Bauteil | mm | Vorgabe |
| $t_w$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
z_2 = w_2 + \frac{t_w}{2} = 50\,\mathrm{mm} + \frac{7.1\,\mathrm{mm}}{2} = 53.5\,\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.arten.winkelanschluss#Winkelanschluss.form_schreiben|Winkelanschluss.form_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein einzelner Winkel liegt auf einer Seite des Stegs, die Querkraft kommt aber
aus der Mitte des Trägers. Bis zu den Schrauben ist es darum das Wurzelmass und
dazu die halbe Dicke des Stegs. Bei zwei Winkeln fällt das weg: jeder trägt die
Hälfte, und die beiden heben sich auf.
