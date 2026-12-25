---
erzeugt: 1266656c24a7
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.3.4.3.1"
---
> [!info] Normstelle
> SIA 262:2025, 4.3.4.3.1

*In der Herleitung: «Was die Fuge auf Druck trägt»*

$$
N_{Rd} = b \cdot d \cdot f_{c,F}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b$ | Breite des Streifens, für den die Kräfte gelten | mm | Vorgabe |
| $d$ | Dicke der Fuge, in der Richtung von V | mm | Vorgabe |
| $f_{c,F}$ | – | N/mm² | [[Druckfestigkeit in einer Fuge]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
N_{Rd} = b \cdot d \cdot f_{c,F} = 1000\,\mathrm{mm} \cdot 400\,\mathrm{mm} \cdot 10\,\mathrm{N}/\mathrm{mm}^{2} = 4000\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_fuge#Fugenmoment|Fugenmoment._druck]]

## Themen

- [[Normalkraft und Moment in der Fuge]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ohne Moment drückt die ganze Fläche. Die Stäbe zählen auf Druck nicht mit: das liegt
auf der sicheren Seite.
