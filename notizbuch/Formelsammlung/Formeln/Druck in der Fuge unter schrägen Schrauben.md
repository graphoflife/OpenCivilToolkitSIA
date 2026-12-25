---
erzeugt: 86c0592e114a
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Was die schrägen Schrauben in die Fuge drücken»*

$$
N_{K,Ed} = \frac{V_{Ed}}{\tan \alpha} - N_{Ed}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $V_{Ed}$ | – | kN | Zwischenwert |
| $\alpha$ | Winkel zwischen Schraube und Achse des Nebenträgers | ° | Vorgabe |
| $N_{Ed}$ | – | kN | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
N_{K,Ed} = \frac{V_{Ed}}{\tan \alpha} - N_{Ed} = \frac{8\,\mathrm{kN}}{\tan 45{}^{\circ}} - 0\,\mathrm{kN} = 8\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_vollgewinde#Fugendruck.an_schrauben|Fugendruck.an_schrauben]]

## Themen

- [[Druck zwischen den Hölzern]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Schrauben ziehen die Hölzer mit $V/\tan\alpha$ aneinander. Eine Zugkraft im
Nebenträger nimmt davon weg, ein Druck kommt dazu. Bleibt nichts übrig, öffnet
sich die Fuge, und diese Anordnung trägt nicht mehr.

Reibung in der Fuge hülfe mit; sie ist nicht gerechnet.
