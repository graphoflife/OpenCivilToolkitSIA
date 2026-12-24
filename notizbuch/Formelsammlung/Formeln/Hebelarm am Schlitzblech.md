---
erzeugt: bcdc5e0a854e
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 6.1.1.10"
---
> [!info] Normstelle
> SIA 265:2012, 6.1.1.10

*In der Herleitung: «Hebelarm vom Gelenk zu den Stiften»*

$$
z = u + a_3 + \frac{\left(n_2 - 1\right) \cdot a_1}{2}
$$

*In der Herleitung: «Hebelarm vom Gelenk zu den Stiften»*

$$
z = u + a_3
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $u$ | Vom Gelenk bis zum Hirnholz | mm | Vorgabe |
| $a_3$ | Von der vordersten Spalte bis zum Hirnholz | mm | Vorgabe |
| $n_2$ | Hintereinander, längs der Faser | – | Vorgabe |
| $a_1$ | Abstand untereinander, längs der Faser | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
z = u + a_3 + \frac{\left(n_2 - 1\right) \cdot a_1}{2} = 20\,\mathrm{mm} + 85\,\mathrm{mm} + \frac{\left(4 - 1\right) \cdot 85\,\mathrm{mm}}{2} = 232.5\,\mathrm{mm}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
z = u + a_3 = 20\,\mathrm{mm} + 85\,\mathrm{mm} = 105\,\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.arten.holzende#Holzverbindung.hebelarm_schreiben|Holzverbindung.hebelarm_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

$V$, $N$ und $M$ gelten am Gelenk, dem Punkt, an dem das Holz im Tragwerk
gehalten ist. Bis zum Schwerpunkt der Stabdübel wächst das Moment um $V \cdot
z$. Die Widerstände der Norm gelten ohne äussere Ausmitten; darum gehört dieses
Moment in die Kräfte der Stabdübel.
