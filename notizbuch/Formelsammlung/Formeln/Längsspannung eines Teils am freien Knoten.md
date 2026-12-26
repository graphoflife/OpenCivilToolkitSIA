---
erzeugt: fd31a9f04f59
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Längsspannung, alles zusammen»*

$$
\sigma = \frac{N_{Ed}}{A}
$$

*In der Herleitung: «Längsspannung, alles zusammen»*

$$
\sigma = \frac{N_{Ed}}{A} + \frac{M_{y,Ed}}{W_{el,y}}
$$

*In der Herleitung: «Längsspannung, alles zusammen»*

$$
\sigma = \frac{N_{Ed}}{A} + \frac{M_{y,Ed}}{W_{el,y}} + \frac{M_{z,Ed}}{W_{el,z}}
$$

*In der Herleitung: «Längsspannung, alles zusammen»*

$$
\sigma = \frac{M_{y,Ed}}{W_{el,y}}
$$

*In der Herleitung: «Längsspannung, alles zusammen»*

$$
\sigma = \frac{N_{Ed}}{A} + \frac{M_{z,Ed}}{W_{el,z}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $N_{Ed}$ | – | kN | Zwischenwert |
| $A$ | – | mm² | Zwischenwert |
| $M_{y,Ed}$ | – | kNm | Zwischenwert |
| $W_{el,y}$ | – | cm³ | Zwischenwert |
| $M_{z,Ed}$ | – | kNm | Zwischenwert |
| $W_{el,z}$ | – | cm³ | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\sigma = \frac{N_{Ed}}{A} = \frac{140\,\mathrm{kN}}{696\,\mathrm{mm}^{2}} = 201.1\,\mathrm{N}/\mathrm{mm}^{2}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\sigma = \frac{N_{Ed}}{A} + \frac{M_{y,Ed}}{W_{el,y}} = \frac{30.1\,\mathrm{kN}}{3300\,\mathrm{mm}^{2}} + \frac{5.547\,\mathrm{kNm}}{121\,\mathrm{cm}^{3}} = 55\,\mathrm{N}/\mathrm{mm}^{2}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\sigma = \frac{N_{Ed}}{A} + \frac{M_{y,Ed}}{W_{el,y}} + \frac{M_{z,Ed}}{W_{el,z}} = \frac{7.8\,\mathrm{kN}}{3300\,\mathrm{mm}^{2}} + \frac{3.87\,\mathrm{kNm}}{121\,\mathrm{cm}^{3}} + \frac{0.083\,\mathrm{kNm}}{8.25\,\mathrm{cm}^{3}} = 44.4\,\mathrm{N}/\mathrm{mm}^{2}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\sigma = \frac{M_{y,Ed}}{W_{el,y}} = \frac{8.4\,\mathrm{kNm}}{66.67\,\mathrm{cm}^{3}} = 126\,\mathrm{N}/\mathrm{mm}^{2}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\sigma = \frac{N_{Ed}}{A} + \frac{M_{z,Ed}}{W_{el,z}} = \frac{25\,\mathrm{kN}}{3000\,\mathrm{mm}^{2}} + \frac{0.275\,\mathrm{kNm}}{6\,\mathrm{cm}^{3}} = 54.2\,\mathrm{N}/\mathrm{mm}^{2}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_frei#Freierteil|Freierteil._schreiben]]

## Themen

- [[Schnitte der Teile]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Längskraft und Momente dehnen denselben Querschnitt. Elastisch gerechnet treffen
sich die drei Anteile an einer Ecke, und dort werden sie alle positiv
zusammengezählt. Wo der Querschnitt Reserven hat, weil er durchplastifizieren
kann, bleiben sie ungenutzt.
