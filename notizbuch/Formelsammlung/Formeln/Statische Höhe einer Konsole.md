---
erzeugt: d20bc3b6fecf
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Höhe vom Zugband bis unten»*

$$
d = h - c - \frac{\varnothing}{2}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $h$ | Höhe der Konsole an der Stütze | mm | Vorgabe |
| $c$ | Überdeckung des Zugbands, oben, zur Seite und vorn | mm | Vorgabe |
| $\varnothing$ | Durchmesser der Stäbe des Zugbands | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
d = h - c - \frac{\varnothing}{2} = 400\,\mathrm{mm} - 35\,\mathrm{mm} - \frac{14\,\mathrm{mm}}{2} = 358\,\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.arten.betonauflager#Betonauflager.form_schreiben|Betonauflager.form_schreiben]]
- [[opencivil.verbindungen.arten.konsole#Konsole.form_schreiben|Konsole.form_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Vom unteren Rand der Konsole bis zur Mitte der Stäbe des Zugbands. Die Stäbe
liegen in einer Lage.
