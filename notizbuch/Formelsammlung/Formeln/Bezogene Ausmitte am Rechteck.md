---
erzeugt: a6635cef8c2e
art: formel
tags: [formel]
normstelle: "SIA 267:2013, 8.5.3.6, (39)"
---
> [!info] Normstelle
> SIA 267:2013, 8.5.3.6, (39)

*In der Herleitung: «Bezogene Ausmitte»*

$$
\eta_e = \sqrt{\left(\frac{e_b}{b}\right)^{2} + \left(\frac{e_L}{L}\right)^{2}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $e_b$ | Ausmitte der Last an der Sohle | m | [[Ausmitte an der Sohle]] |
| $b$ | Breite des Fundaments | m | Vorgabe |
| $e_L$ | Ausmitte der Last an der Sohle | m | [[Ausmitte an der Sohle]] |
| $L$ | Länge des Fundaments | m | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\eta_e = \sqrt{\left(\frac{e_b}{b}\right)^{2} + \left(\frac{e_L}{L}\right)^{2}} = \sqrt{\left(\frac{0.133\,\mathrm{m}}{2\,\mathrm{m}}\right)^{2} + \left(\frac{0.4\,\mathrm{m}}{3\,\mathrm{m}}\right)^{2}} = 0.149
$$

## Im Code

- [[opencivil.geotechnik.ausmitte#kippen_schreiben|kippen_schreiben]]

## Themen

- [[Kippen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Am Rechteck kann die Last in beide Richtungen zugleich aus der Mitte
rücken. Gleichung (39) in SIA 267:2013, 8.5.3.6, bezieht jede Ausmitte auf
ihre Seite und nimmt die Quadrate zusammen; die erlaubten Lagen der
Resultierenden bilden so eine Ellipse um die Mitte, mit den Halbachsen
$b/3$ und $L/3$. In einer Richtung allein ist es dieselbe Grenze wie am
Streifen ([[Grenzausmitte des Kippens am Streifen]]).
