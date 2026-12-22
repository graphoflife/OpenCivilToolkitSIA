---
erzeugt: b6367617113d
art: formel
tags: [formel]
normstelle: ["SIA 262:2025, 4.4.1.3", "SIA 262:2025, 4.4.2.3.7"]
---
> [!info] Normstellen
> SIA 262:2025, 4.4.1.3 · SIA 262:2025, 4.4.2.3.7

*In der Herleitung: «Rissaktive Dicke: die dünnste Wand»*

$$
t = \min\left[b;\ h;\ t_w\right]
$$

*In der Herleitung: «Rissaktive Dicke: die dünnste Wand, höchstens 500 mm»*

$$
t = \min\left[500\,\mathrm{mm};\ b;\ h;\ t_w\right]
$$

*In der Herleitung: «Rissaktive Dicke: die kleinere Abmessung»*

$$
t = \min\left[b;\ h\right]
$$

*In der Herleitung: «Rissaktive Dicke unter Zug: die kleinste Abmessung»*

$$
t = \min\left[h;\ b;\ t_w\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b$ | Ausdehnung des Betons in y | mm | Zwischenwert |
| $h$ | Ausdehnung des Betons in z | mm | Zwischenwert |
| $t_w$ | Dicke der dünnsten Wand | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
t = \min\left[b;\ h;\ t_w\right] = \min\left[800\,\mathrm{mm};\ 600\,\mathrm{mm};\ 150\,\mathrm{mm}\right] = 150\,\mathrm{mm}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
t = \min\left[500\,\mathrm{mm};\ b;\ h;\ t_w\right] = \min\left[500\,\mathrm{mm};\ 800\,\mathrm{mm};\ 600\,\mathrm{mm};\ 150\,\mathrm{mm}\right] = 150\,\mathrm{mm}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
t = \min\left[b;\ h\right] = \min\left[400\,\mathrm{mm};\ 400\,\mathrm{mm}\right] = 400\,\mathrm{mm}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
t = \min\left[h;\ b;\ t_w\right] = \min\left[600\,\mathrm{mm};\ 800\,\mathrm{mm};\ 150\,\mathrm{mm}\right] = 150\,\mathrm{mm}
$$

## Im Code

- [[opencivil.nachweis.rissgroessen#protokoll_risskraft_querschnitt|protokoll_risskraft_querschnitt]]
- [[opencivil.spannungsanalyse.schnitt#Schnittpaar.herleitung_dicke_unter_zug|Schnittpaar.herleitung_dicke_unter_zug]]

## Themen

- [[Sprödes Versagen unter Zug]]
- [[Zwängung auf Normalkraft]]
- [[Spannung-Dehnung-Analyse]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Bei einer Zwängung auf Normalkraft reisst der ganze Querschnitt. Wie bei der
Platte mindert $k_t = 1/(1 + 0.5 \cdot t)$ die Zugfestigkeit eines dicken
Bauteils, das nicht über die ganze Dicke zugleich reisst. Die Platte hat
eine Dicke, ein gezeichneter Querschnitt zwei Abmessungen: angesetzt wird
die kleinste Abmessung des Betons (SIA 262, 4.4.1.3). Bei einem Rechteck ist
das seine Dicke, wie bei der Platte. Bei Steg, Flansch oder Hohlkasten ist es
die dünnste Wand $t_w$, gemessen in der Zeichnung: ein Gebäudekern aus Wänden
von 250 mm reisst über 250 mm, nicht über die Breite des Hauses.

Mit dem Schalter «500 mm» gilt bei massigen Bauteilen $k_t$ für 500 mm, und
in die [[Risskraft des ganzen Querschnitts]] geht nur der Beton bis 250 mm
vom Rand ein (SIA 262, 4.4.2.3.7). Unter zentrischem Zug sind alle Ränder
gezogen, auch die einer Aussparung; wo zwei Betone aneinanderstossen, ist
kein Rand.
