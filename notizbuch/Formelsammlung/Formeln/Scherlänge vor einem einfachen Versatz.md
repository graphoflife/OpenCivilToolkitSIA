---
erzeugt: ac94b6e3944d
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Länge, auf der das Vorholz abschert»*

$$
a = a_v + t_v \cdot \tan \frac{\beta}{2}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $a_v$ | Vorholz des Gurts, von seinem Ende bis zum Einschnitt | mm | Vorgabe |
| $t_v$ | Tiefe des Einschnitts | mm | Vorgabe |
| $\beta$ | Winkel zwischen Strebe und Gurt | ° | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
a = a_v + t_v \cdot \tan \frac{\beta}{2} = 250\,\mathrm{mm} + 40\,\mathrm{mm} \cdot \tan \frac{45{}^{\circ}}{2} = 267\,\mathrm{mm}
$$

## Gebraucht von

- [[Widerstand des Vorholzes eines Versatzes]]

## Im Code

- [[opencivil.verbindungen.nachweise_versatz#Versatzgurt|Versatzgurt._vorholz]]

## Themen

- [[Gurt am Versatz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Riss beginnt an der tiefsten Stelle des Einschnitts und läuft längs der Faser
zum Ende des Gurts. Weil die Stirn schräg steht, liegt diese Stelle etwas weiter
hinten als der Beginn des Einschnitts.
