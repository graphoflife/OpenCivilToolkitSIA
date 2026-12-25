---
erzeugt: 7560e74c4e1b
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Fläche, die unter der Schwelle drückt»*

$$
A_{eff} = b \cdot l
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b$ | Breite der Schwelle | mm | Vorgabe |
| $l$ | Länge des Streifens, für den die Kräfte gelten | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
A_{eff} = b \cdot l = 140\,\mathrm{mm} \cdot 1000\,\mathrm{mm} = 140000\,\mathrm{mm}^{2}
$$

## Im Code

- [[opencivil.verbindungen.arten.schwellebeton#SchwelleAufBeton.form_schreiben|SchwelleAufBeton.form_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Breite der Schwelle mal die Länge des Streifens, für den die Kräfte gelten. Mit
1000 mm sind es Kräfte je Meter.
