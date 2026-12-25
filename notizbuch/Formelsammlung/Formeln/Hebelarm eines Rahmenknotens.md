---
erzeugt: 1fefbaed47e2
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Zwischen den Achsen der Flansche des Trägers»*

$$
z = h_T - t_{f,T}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $h_T$ | – | mm | Zwischenwert |
| $t_{f,T}$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
z = h_T - t_{f,T} = 300\,\mathrm{mm} - 10.7\,\mathrm{mm} = 289.3\,\mathrm{mm}
$$

## Gebraucht von

- [[Anteil des Stegs am Moment eines Rahmenknotens]]

## Im Code

- [[opencivil.verbindungen.arten.rahmenknoten#Rahmenknoten.form_schreiben|Rahmenknoten.form_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Von der Mitte des einen Flanschs zur Mitte des anderen. Ein höherer Träger
braucht für dasselbe Moment weniger Kraft in den Flanschen, und auch das
Schubfeld der Stütze bekommt weniger.
