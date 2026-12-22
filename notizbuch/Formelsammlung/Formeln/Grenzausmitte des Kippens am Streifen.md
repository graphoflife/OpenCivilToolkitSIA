---
erzeugt: c7b8daabd3d5
art: formel
tags: [formel]
normstelle: "SIA 267:2013, 8.5.3.6, (38)"
---
> [!info] Normstelle
> SIA 267:2013, 8.5.3.6, (38)

*In der Herleitung: «Grenzausmitte: die doppelte Kernweite»*

$$
e_{gr} = \frac{B}{3}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $B$ | Breite der Sohle | m | [[Breite der Sohle einer Winkelstützmauer]], [[Breite der Sohle einer Schwergewichtsmauer]], Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
e_{gr} = \frac{B}{3} = \frac{3.1\,\mathrm{m}}{3} = 1.033\,\mathrm{m}
$$

## Im Code

- [[opencivil.geotechnik.ausmitte#kippen_schreiben|kippen_schreiben]]

## Themen

- [[Kippen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Klafft die Fuge, ist die Pressung unter dem Streifen ein Dreieck, und
seine Resultierende liegt im Drittel seiner Länge. Steht die Last um $b/3$
neben der Mitte, ist das Dreieck $3\,(b/2 - b/3) = b/2$ lang: die Fuge
klafft bis zur Achse. Das ist die Grenze (38) in SIA 267:2013, 8.5.3.6, die
doppelte Kernweite $b/6$. Das Kippen ist dort ein Grenzzustand Typ 1; die
Kombination dafür gehört nach Typ 1 gebildet (SIA 260:2013, Tabelle 1).
