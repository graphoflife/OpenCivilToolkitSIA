---
erzeugt: 2e903a1b2a95
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.2.1.5, Figur 12"
---
> [!info] Normstelle
> SIA 262:2025, 4.2.1.5, Figur 12

*In der Herleitung: «Tiefe des Spannungsblocks»*

$$
a = \frac{F_s}{B_y \cdot f_{cd}}
$$

*In der Herleitung: «Tiefe des Spannungsblocks, je Meter»*

$$
a = \frac{F_s}{f_{cd}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $F_s$ | – | kN | [[Zugkraft der Bewehrung]] |
| $B_y$ | Länge der Sohle in y | m | Vorgabe |
| $f_{cd}$ | Bemessungswert der Betondruckfestigkeit | N/mm² | [[Bemessungswert der Betondruckfestigkeit]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
a = \frac{F_s}{B_y \cdot f_{cd}} = \frac{1282.1\,\mathrm{kN}}{2.2\,\mathrm{m} \cdot 20\,\mathrm{N}/\mathrm{mm}^{2}} = 29.1\,\mathrm{mm}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
a = \frac{F_s}{f_{cd}} = \frac{535.4\,\mathrm{kN}/\mathrm{m}}{20\,\mathrm{N}/\mathrm{mm}^{2}} = 26.8\,\mathrm{mm}
$$

## Gebraucht von

- [[Druckzonenhöhe aus dem Spannungsblock]]
- [[Innerer Hebelarm]]

## Im Code

- [[opencivil.fundament.gemeinsam#biegewiderstand_schreiben|biegewiderstand_schreiben]]

## Themen

- [[Biegung]]
- [[Obere Bewehrung]]
- [[Sprödes Versagen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Im Bruchzustand fliesst die Bewehrung und zieht mit $F_s$; der Beton oben
drückt dagegen. Statt der wirklichen, gekrümmten Verteilung rechnet das
Werkzeug mit dem Spannungsblock: über die Tiefe $a$ überall $f_{cd}$
(SIA 262:2025, 4.2.1.5, Figur 12). $a$ folgt aus dem Gleichgewicht: der
Block über die Breite $B_y$ nimmt $F_s$ auf; am Streifen gilt das je
Meter, mit 1 m Breite.

Im Beispiel: $1282.1\,\mathrm{kN}/(2.2\,\mathrm{m} \cdot 20\,\mathrm{N/mm^2}) = 29.1$ mm,
wenig gegen $d = 542$ mm. Daraus folgen die Druckzonenhöhe $x = a/0.85$ und
der [[Innerer Hebelarm|innere Hebelarm]] $z = d - a/2$. Ist der Querschnitt
kein Rechteck, rechnet das Werkzeug zuerst die [[Gedrückte Fläche]] und
sucht die Tiefe, in der die Breite sie deckt. Für die obere Bewehrung
liegt der Block unten.
