---
erzeugt: 9939919fa580
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Ausmitte»*

$$
e = \frac{M_S}{N_S}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $M_S$ | – | kNm/m | Zwischenwert, [[Moment an der Sohle]] |
| $N_S$ | – | kN/m | Zwischenwert, [[Normalkraft an der Sohle]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
e = \frac{M_S}{N_S} = \frac{78.9\,\mathrm{kNm}/\mathrm{m}}{203.5\,\mathrm{kN}/\mathrm{m}} = 0.388\,\mathrm{m}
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

- [[Kippen]]
- [[Resultierende im Kern]]
- [[Grundbruch]]
- [[Fundament]]
- [[Gleiten]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein Moment an der Sohle schiebt die Resultierende aus der Mitte, um
$e = M/N$ – je Richtung für sich: $e_b$ aus $M_b$ quer, $e_L$ aus $M_L$
längs. Am Streifen gibt es nur $e_b$, aus dem Moment je Meter. Mit ihr
rechnen die [[Wirksame Breite der Sohle|wirksame Breite]] und
[[Wirksame Länge der Sohle|Länge]] des Grundbruchs und das [[Kippen]];
dort zählt nur ihr Betrag, nicht ihr Vorzeichen.
