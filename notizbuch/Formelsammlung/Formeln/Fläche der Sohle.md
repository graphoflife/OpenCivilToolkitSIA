---
erzeugt: 96d06ac104c6
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Fläche der Sohle»*

$$
A = B_x \cdot B_y
$$

*In der Herleitung: «Sohle, je Meter»*

$$
A = B \cdot 1\,\mathrm{m}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $B_x$ | Länge der Sohle in x | m | Vorgabe |
| $B_y$ | Länge der Sohle in y | m | Vorgabe |
| $B$ | Breite der Sohle | m | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
A = B_x \cdot B_y = 2.6\,\mathrm{m} \cdot 2.2\,\mathrm{m} = 5.72\,\mathrm{m}^{2}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
A = B \cdot 1\,\mathrm{m} = 1.2\,\mathrm{m} \cdot 1\,\mathrm{m} = 1.2\,\mathrm{m}^{2}
$$

## Gebraucht von

- [[Querschnittsfläche der Auflast]]
- [[Volumen der Auflast]]

## Im Code

- [[opencivil.fundament.herleitung#gewicht_schreiben|gewicht_schreiben]]

## Themen

- [[Fundament]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Sohle ist die Unterseite, mit der das Fundament auf dem Boden steht: beim
Einzelfundament das Rechteck $B_x \times B_y$ um die Stützenachse, im Beispiel
$2.6 \cdot 2.2 = 5.72$ m². Der Streifen rechnet je Meter Länge; seine Sohle
ist die Breite $B$ mal 1 m.

Über $A$ verteilt sich alles, was das Fundament trägt: die Last der Stütze,
sein Gewicht und die Auflast. Daraus folgen die [[Mittlere Pressung]] für die
Setzung und das [[Gewicht je Fläche]] über einer klaffenden Fuge. Geneigte
Seiten machen das Fundament oben breiter, nicht die Sohle: in der Rechnung
drückt stets nur $A$ auf den Boden.
