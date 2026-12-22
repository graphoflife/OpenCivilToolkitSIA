---
erzeugt: a60fb24cc70b
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.2.1.5, Figur 12"
---
> [!info] Normstelle
> SIA 262:2025, 4.2.1.5, Figur 12

*In der Herleitung: «Druckzonenhöhe»*

$$
x = \frac{a}{0.85}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $a$ | – | mm | [[Tiefe des Spannungsblocks]], Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
x = \frac{a}{0.85} = \frac{36.9\,\mathrm{mm}}{0.85} = 43.4\,\mathrm{mm}
$$

## Im Code

- [[opencivil.fundament.gemeinsam#biegewiderstand_schreiben|biegewiderstand_schreiben]]

## Themen

- [[Biegung]]
- [[Sprödes Versagen]]
- [[Obere Bewehrung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Spannungsblock ersetzt die wirkliche Verteilung der Betonspannung durch
ein Rechteck: überall $f_{cd}$, aber nur über 85 % der Druckzone
(SIA 262:2025, 4.2.1.5, Figur 12). Aus der Tiefe $a$ des Blocks, die das
Gleichgewicht mit der Zugkraft der Bewehrung liefert, folgt darum die ganze
Druckzonenhöhe $x = a/0.85$; im Beispiel aus $a = 29.1$ mm $x = 34.3$ mm.

Für den Biegewiderstand zählt nur $a$. $x$ braucht das Werkzeug für die
Duktilität: am Anschnitt muss die [[Bezogene Druckzonenhöhe]] $x/d$ unter
ihrer [[Grenze der bezogenen Druckzonenhöhe|Grenze]] bleiben. Im Fundament ist die
Druckzone meist sehr flach, weil sie über die ganze Breite der Sohle reicht.
