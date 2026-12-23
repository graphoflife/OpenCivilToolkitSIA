---
erzeugt: f87d4e037144
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Widerstandsmoment an der Kante der Ausklinkung»*

$$
W_A = \frac{I_A}{z_s}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $I_A$ | – | cm⁴ | [[Trägheitsmoment an der Ausklinkung]] |
| $z_s$ | – | mm | [[Schwerpunkt an der Ausklinkung]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
W_A = \frac{I_A}{z_s} = \frac{2341\,\mathrm{cm}^{4}}{186.5\,\mathrm{mm}} = 125.5\,\mathrm{cm}^{3}
$$

## Gebraucht von

- [[Normalspannung an der Ausklinkung]]

## Im Code

- [[opencivil.verbindungen.nachweise#Ausklinkung.fall|Ausklinkung.fall]]

## Themen

- [[Träger an der Ausklinkung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Das Trägheitsmoment, geteilt durch den Abstand zur Faser, die am weitesten weg
liegt. Das ist die Kante der Ausklinkung, der freie Rand des Stegs.
