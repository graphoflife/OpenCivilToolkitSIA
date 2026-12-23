---
erzeugt: 7ed7da519768
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Fläche von Steg und Flansch»*

$$
A_A = t_w \cdot h_w + b \cdot t_f
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $t_w$ | – | mm | Zwischenwert |
| $h_w$ | – | mm | Zwischenwert |
| $b$ | – | mm | Zwischenwert |
| $t_f$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
A_A = t_w \cdot h_w + b \cdot t_f = 7.1\,\mathrm{mm} \cdot 249.3\,\mathrm{mm} + 150\,\mathrm{mm} \cdot 10.7\,\mathrm{mm} = 3375\,\mathrm{mm}^{2}
$$

## Gebraucht von

- [[Normalspannung an der Ausklinkung]]
- [[Schwerpunkt an der Ausklinkung]]

## Im Code

- [[opencivil.verbindungen.nachweise#Ausklinkung.fall|Ausklinkung.fall]]

## Themen

- [[Träger an der Ausklinkung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Oben ist der Flansch weg. Übrig bleibt ein T: der Steg bis zur Kante der
Ausklinkung und der untere Flansch. Die Ausrundungen dazwischen zählen nicht
mit, das ist auf der sicheren Seite.
