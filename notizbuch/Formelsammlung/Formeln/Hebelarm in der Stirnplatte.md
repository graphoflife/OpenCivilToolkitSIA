---
erzeugt: e002ed0e2665
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Vom Steg zu den Schrauben einer Seite»*

$$
b_a = \frac{w - t_w}{2}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $w$ | Abstand der beiden Spalten, quer zum Steg | mm | Vorgabe |
| $t_w$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
b_a = \frac{w - t_w}{2} = \frac{110\,\mathrm{mm} - 7.1\,\mathrm{mm}}{2} = 51.5\,\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.arten.stirnplatte#Stirnplatte.form_schreiben|Stirnplatte.form_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Querkraft kommt im Steg an und muss zu den Schrauben daneben. Jede Hälfte
der Platte trägt die Hälfte davon über den Hebelarm $b_a$, wie ein kurzer,
hoher Kragarm in der Ebene der Platte. Gemessen ist bis zur Mitte der
Schrauben, ab der Seite des Stegs. Bei einer niedrigen Platte mit weit
auseinander stehenden Schrauben zählt dieses Moment, sonst kaum.
