---
erzeugt: 3a150183612b
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

$$
u = \frac{h - h_P}{\tan \alpha}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $h$ | Höhe des Fundaments an der Stütze oder Wand | m | Vorgabe |
| $h_P$ | Dicke der Bodenplatte | m | Vorgabe |
| $\alpha$ | Neigung der Seiten gegen die Waagrechte | ° | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
u = \frac{h - h_P}{\tan \alpha} = \frac{0.7\,\mathrm{m} - 0.3\,\mathrm{m}}{\tan 60{}^{\circ}} = 0.231\,\mathrm{m}
$$

## Gebraucht von

- [[Querschnittsfläche des Fundaments]]
- [[Volumen]]

## Im Code

- [[opencivil.fundament.herleitung#_u_schreiben|_u_schreiben]]

## Themen

- [[Fundament]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Sind die Seiten geneigt, ist das Fundament oben breiter als an der Sohle, je
Seite um $u$: die Höhe der Schräge geteilt durch $\tan\alpha$. Am Trog reicht
die Schräge über die ganze Höhe, $u = h/\tan\alpha$; an der Vertiefung einer
Bodenplatte nur bis zu deren Unterkante, $u = (h - h_P)/\tan\alpha$ – im
Beispiel $(0.7 - 0.3)/\tan 60^\circ = 0.231$ m. Senkrechte Seiten greifen
nicht aus.

Mit $u$ rechnen das [[Volumen]] des Betons und die Fläche oben, über der die
Auflast liegt. Gepresst wird trotzdem nur die Sohle: der Überstand liegt auf
der geneigten Wand der Baugrube. In der Bodenplatte sagt $u$, wo die
Unterseite der Platte an die Vertiefung stösst; an dieser einspringenden Ecke
liegen die Schnitte der Platte für Querkraft und Durchstanzen.
