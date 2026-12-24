---
erzeugt: 10c3b4e85b1b
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Dicke des Mittelholzes»*

$$
t_2 = \frac{b - m \cdot s - 2 \cdot t_1}{m - 1}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b$ | Breite des Holzes | mm | Vorgabe |
| $m$ | – | – | Zwischenwert |
| $s$ | Breite eines Schlitzes | mm | Vorgabe |
| $t_1$ | Dicke des Seitenholzes | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
t_2 = \frac{b - m \cdot s - 2 \cdot t_1}{m - 1} = \frac{240\,\mathrm{mm} - 3 \cdot 10\,\mathrm{mm} - 2 \cdot 30\,\mathrm{mm}}{3 - 1} = 75\,\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.arten.schlitzblech#Schlitzblech.lagen_schreiben|Schlitzblech.lagen_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Was nach den Schlitzen und den beiden Seitenhölzern übrig bleibt, gleichmässig
auf die Zwischenräume verteilt.
