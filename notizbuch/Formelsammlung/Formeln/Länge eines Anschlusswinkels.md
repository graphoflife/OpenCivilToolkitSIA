---
erzeugt: de25b43b090c
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Länge der Winkel»*

$$
h_W = \left(n_1 - 1\right) \cdot p_1 + 2 \cdot e_1
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $n_1$ | Schrauben übereinander, in jedem Schenkel | – | Vorgabe |
| $p_1$ | Abstand der Schrauben übereinander | mm | Vorgabe |
| $e_1$ | Randabstand im Winkel oben und unten | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
h_W = \left(n_1 - 1\right) \cdot p_1 + 2 \cdot e_1 = \left(3 - 1\right) \cdot 60\,\mathrm{mm} + 2 \cdot 40\,\mathrm{mm} = 200\,\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.arten.winkelanschluss#Winkelanschluss.form_schreiben|Winkelanschluss.form_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Zwischen n Schrauben übereinander liegen n − 1 Abstände; oben und unten kommt
der Randabstand dazu. So lang muss auch der gerade Teil des Stegs sein, an dem
der Winkel liegt.
