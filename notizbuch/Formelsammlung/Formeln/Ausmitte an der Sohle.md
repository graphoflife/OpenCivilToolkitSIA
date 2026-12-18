---
erzeugt: eb58e6e03032
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Ausmitte»*

$$
e_b = \frac{M_b}{N_{Ed}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $M_b$ | Moment um die Längsachse, es schiebt die Last quer | kNm/m | Zwischenwert |
| $N_{Ed}$ | Einwirkung normal zur Sohle | kN/m | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
e_b = \frac{M_b}{N_{Ed}} = \frac{7.5\,\mathrm{kNm}/\mathrm{m}}{47.1\,\mathrm{kN}/\mathrm{m}} = 0.159\,\mathrm{m}
$$

## Gebraucht von

- [[Ausmitte, bezogen auf den Kern des Rechtecks]]
- [[Bezogene Ausmitte am Rechteck]]
- [[Wirksame Breite der Sohle]]
- [[Wirksame Länge der Sohle]]

## Im Code

- [[opencivil.fundament.herleitung|_fall_schreiben]]
- [[opencivil.geotechnik.ausmitte#ausmitte_schreiben|ausmitte_schreiben]]

## Themen

- [[Grundbruch]]
- [[Kippen]]
- [[Fundament]]
- [[Resultierende im Kern]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein Moment an der Sohle schiebt die Resultierende aus der Mitte, um
$e = M/N$ – je Richtung für sich: $e_b$ aus $M_b$ quer, $e_L$ aus $M_L$
längs. Am Streifen gibt es nur $e_b$, aus dem Moment je Meter. Mit ihr
rechnen die [[Wirksame Breite der Sohle|wirksame Breite]] und
[[Wirksame Länge der Sohle|Länge]] des Grundbruchs und das [[Kippen]];
dort zählt nur ihr Betrag, nicht ihr Vorzeichen.
