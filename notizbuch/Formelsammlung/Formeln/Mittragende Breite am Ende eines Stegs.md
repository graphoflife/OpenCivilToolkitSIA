---
erzeugt: 5891bdff452a
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 4.6.2.1, Figur 10"
---
> [!info] Normstelle
> SIA 263:2013, 4.6.2.1, Figur 10

*In der Herleitung: «Breite, auf der der Steg der Stütze mitträgt, bis zu ihrem Ende»*

$$
b_{w,o} = t_{f,T} + 5 \cdot t_{f,S} + \min\left[5 \cdot t_{f,S};\ c_o\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $t_{f,T}$ | – | mm | Zwischenwert |
| $t_{f,S}$ | – | mm | Zwischenwert |
| $c_o$ | Von der Oberkante des Trägers zum Ende der Stütze | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  b_{w,o} &= t_{f,T} + 5 \cdot t_{f,S} + \min\left[5 \cdot t_{f,S};\ c_o\right] \\
  &= 10.7\,\mathrm{mm} + 5 \cdot 10\,\mathrm{mm} + \min\left[5 \cdot 10\,\mathrm{mm};\ 20\,\mathrm{mm}\right] \\
  &= 80.7\,\mathrm{mm}
\end{aligned}
$$

## Gebraucht von

- [[Krafteinleitung mit Rippen]]

## Im Code

- [[opencivil.verbindungen.arten.rahmenknoten#Rahmenknoten._stelle_schreiben|Rahmenknoten._stelle_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Wie [[Mittragende Breite unter einem Flansch]], nur geht es nach oben nicht
weiter als bis zum Ende der Stütze. Ein Überstand von fünf Flanschdicken stellt
die ganze Breite her.
