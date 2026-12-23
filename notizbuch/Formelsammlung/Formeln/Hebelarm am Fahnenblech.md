---
erzeugt: 2fbf3849074a
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 6.6.3.1"
---
> [!info] Normstelle
> SIA 263:2013, 6.6.3.1

*In der Herleitung: «Hebelarm von der Naht zu den Schrauben»*

$$
z = g + e_T
$$

*In der Herleitung: «Hebelarm von der Naht zu den Schrauben»*

$$
z = g + e_T + \frac{p_2}{2}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $g$ | Spalt zwischen dem Träger und dem tragenden Bauteil | mm | Vorgabe |
| $e_T$ | Randabstand im Steg zum Ende des Trägers | mm | Vorgabe |
| $p_2$ | Abstand der Schrauben nebeneinander | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
z = g + e_T = 10\,\mathrm{mm} + 40\,\mathrm{mm} = 50\,\mathrm{mm}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
z = g + e_T + \frac{p_2}{2} = 100\,\mathrm{mm} + 45\,\mathrm{mm} + \frac{70\,\mathrm{mm}}{2} = 180\,\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.arten.fahnenblech#Fahnenblech.form_schreiben|Fahnenblech.form_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

$V$ geht am Schwerpunkt der Schrauben vom Träger ins Blech und an der Naht in
die Stütze. Dazwischen liegt $z$, und irgendwo muss $V \cdot z$ hin: in die
Schrauben, in Naht und Blech, oder in beide. Mit zwei Lochreihen liegt der
Schwerpunkt um $p_2/2$ weiter aussen.
