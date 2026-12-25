---
erzeugt: 76994de8db57
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Von der Ausklinkung bis zur Mitte der Aufhängung»*

$$
e_h = e_1 + \frac{\left(n_h - 1\right) \cdot s_h}{2}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $e_1$ | Abstand des ersten Bügels von der Ausklinkung | mm | Vorgabe |
| $n_h$ | Bügel der Aufhängung | – | Vorgabe |
| $s_h$ | Abstand der Bügel unter sich | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
e_h = e_1 + \frac{\left(n_h - 1\right) \cdot s_h}{2} = 40\,\mathrm{mm} + \frac{\left(4 - 1\right) \cdot 50\,\mathrm{mm}}{2} = 115\,\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.arten.betonauflager#Betonauflager.form_schreiben|Betonauflager.form_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Bügel teilen sich die Auflagerkraft gleichmässig, ihre Mitte ist die Mitte
zwischen dem ersten und dem letzten. Je dichter sie beieinander und an der
Ausklinkung stehen, desto kürzer wird der Hebelarm in der Nase.
