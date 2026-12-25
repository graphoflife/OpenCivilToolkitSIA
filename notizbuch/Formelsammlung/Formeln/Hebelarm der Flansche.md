---
erzeugt: 9c4a25e02694
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Zwischen den Achsen der Flansche»*

$$
z = h - t_f
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $h$ | – | mm | Zwischenwert |
| $t_f$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
z = h - t_f = 300\,\mathrm{mm} - 10.7\,\mathrm{mm} = 289.3\,\mathrm{mm}
$$

## Gebraucht von

- [[Anteil des Stegs am Moment]]

## Im Code

- [[opencivil.verbindungen.arten.profilstoss#Traegerstoss.form_schreiben|Traegerstoss.form_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Kräfte in den Flanschen greifen in deren Mitte an. Der Hebelarm ist also die
Höhe des Trägers ohne eine Flanschdicke.
