---
erzeugt: deb167c2b95e
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Bewehrung über die ganze Breite der Sohle»*

$$
A_s = a_{sx} \cdot B_y
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $a_{sx}$ | – | mm²/m | [[Bewehrung je Meter]] |
| $B_y$ | Länge der Sohle in y | m | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
A_s = a_{sx} \cdot B_y = 1340\,\mathrm{mm}^{2}/\mathrm{m} \cdot 2.2\,\mathrm{m} = 2949\,\mathrm{mm}^{2}
$$

## Gebraucht von

- [[Zugkraft der Bewehrung]]

## Im Code

- [[opencivil.fundament.gemeinsam#biegewiderstand_schreiben|biegewiderstand_schreiben]]

## Themen

- [[Biegung]]
- [[Obere Bewehrung]]
- [[Sprödes Versagen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein Schnitt quer zur Richtung x läuft über die ganze Breite $B_y$ der Sohle,
und jeder Stab, der ihn kreuzt, trägt mit: $A_s = a_{sx} \cdot B_y$, im
Beispiel $1340\,\mathrm{mm^2/m} \cdot 2.2\,\mathrm{m} = 2949\,\mathrm{mm^2}$.
Das setzt voraus, dass die Bewehrung gleichmässig über die ganze Breite liegt
und am Anschnitt überall fliesst – nach Vorgabe, nicht nachgeschlagen. Eine
ungleiche Beanspruchung über die Breite, mit mehr nahe der Stütze, bildet das
Werkzeug nicht ab.

Der Streifen rechnet je Meter: dort ist $A_s$ einfach $a_{sx}$. Aus $A_s$
folgt die [[Zugkraft der Bewehrung]] $F_s = A_s \cdot f_{yd}$ und mit ihr der
[[Biegewiderstand]].
