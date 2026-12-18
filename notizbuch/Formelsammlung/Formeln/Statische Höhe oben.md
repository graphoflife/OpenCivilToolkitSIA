---
erzeugt: d53e559116ec
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Statische Höhe oben, bis zur Mitte beider Lagen»*

$$
d_o = h - c_o - \varnothing_o
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $h$ | Höhe des Fundaments an der Stütze oder Wand | m | Vorgabe |
| $c_o$ | Überdeckung oben | mm | Vorgabe |
| $\varnothing_o$ | Durchmesser der Bewehrung oben | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
d_o = h - c_o - \varnothing_o = 0.6\,\mathrm{m} - 40\,\mathrm{mm} - 16\,\mathrm{mm} = 544\,\mathrm{mm}
$$

## Im Code

- [[opencivil.fundament.biegung#ObereBewehrung.ein_teil|ObereBewehrung.ein_teil]]

## Themen

- [[Obere Bewehrung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Klafft die Fuge, hängt das Gewicht über dem abgehobenen Teil am Fundament,
und die Oberseite zieht ([[Obere Bewehrung]]). Die Druckzone liegt dann
unten: die statische Höhe misst von der Unterkante bis zur Mitte der
beiden oberen Lagen. Beide haben denselben Durchmesser $\varnothing_o$,
ihre Mitte liegt darum $c_o + \varnothing_o$ unter der Oberkante.

Gerechnet wird am Anschnitt, mit der Höhe $h$ an der Stütze. Im Beispiel:
$600 - 40 - 16 = 544$ mm.
