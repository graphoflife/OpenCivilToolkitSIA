---
erzeugt: 40621651848d
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Breite der Platte»*

$$
b_p = w + 2 \cdot e_2
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $w$ | Abstand der beiden Spalten, quer zum Steg | mm | Vorgabe |
| $e_2$ | Randabstand in der Platte zur Seite | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
b_p = w + 2 \cdot e_2 = 110\,\mathrm{mm} + 2 \cdot 40\,\mathrm{mm} = 190\,\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.arten.stirnplatte#Stirnplatte.form_schreiben|Stirnplatte.form_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die beiden Spalten stehen beidseits des Stegs, um $w$ auseinander, und aussen
kommt je ein Randabstand dazu. $w$ hat eine untere Grenze, die nicht aus der
Festigkeit kommt: die Mutter muss neben Steg und Naht Platz haben, am Flansch
einer Stütze auch neben deren Ausrundung.
