---
erzeugt: 494dac1a16da
art: formel
tags: [formel]
normstelle: "Kap. 11.4"
---
> [!info] Normstelle
> Kap. 11.4

*In der Herleitung: «Grösste Pressung: die Fuge klafft, ein Dreieck»*

$$
\sigma_{N,max} = \frac{2 \cdot N_d}{3 \cdot B_y \cdot \left(\frac{B_x}{2} - \frac{\left|M_{x,S}\right|}{N_d}\right)}
$$

*In der Herleitung: «Grösste Pressung: die Fuge klafft, ein Dreieck»*

$$
\sigma_{N,max} = \frac{2 \cdot N_d}{3 \cdot \left(\frac{B}{2} - \frac{\left|M_S\right|}{N_d}\right)}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $N_d$ | – | kN | Zwischenwert |
| $B_y$ | Länge der Sohle in y | m | Vorgabe |
| $B_x$ | Länge der Sohle in x | m | Vorgabe |
| $M_{x,S}$ | – | kNm | [[Moment an der Sohle]] |
| $B$ | Breite der Sohle | m | Vorgabe |
| $M_S$ | – | kNm/m | [[Moment an der Sohle]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  \sigma_{N,max} &= \frac{2 \cdot N_d}{3 \cdot B_y \cdot \left(\frac{B_x}{2} - \frac{\left|M_{x,S}\right|}{N_d}\right)} \\
  &= \frac{2 \cdot 800\,\mathrm{kN}}{3 \cdot 2.2\,\mathrm{m} \cdot \left(\frac{2.6\,\mathrm{m}}{2} - \frac{\left|456\,\mathrm{kNm}\right|}{800\,\mathrm{kN}}\right)} \\
  &= 332.1\,\mathrm{kN}/\mathrm{m}^{2}
\end{aligned}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\sigma_{N,max} = \frac{2 \cdot N_d}{3 \cdot \left(\frac{B}{2} - \frac{\left|M_S\right|}{N_d}\right)} = \frac{2 \cdot 150\,\mathrm{kN}/\mathrm{m}}{3 \cdot \left(\frac{2\,\mathrm{m}}{2} - \frac{\left|70\,\mathrm{kNm}/\mathrm{m}\right|}{150\,\mathrm{kN}/\mathrm{m}}\right)} = 187.5\,\mathrm{kN}/\mathrm{m}^{2}
$$

## Im Code

- [[opencivil.fundament.herleitung#pressung_schreiben|pressung_schreiben]]

## Themen

- [[Fundament]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Liegt die Resultierende ausserhalb des Kerns, ergäbe die Trapezformel am
fernen Rand Zug, und den nimmt der Boden nicht auf: die Fuge klafft. Dann
trägt nur ein Teil der Sohle, mit einer dreieckigen Pressung, deren
Schwerpunkt unter der Resultierenden liegt. Das Dreieck ist
$3 \cdot (B_x/2 - |e|)$ lang, und am Rand ist die Pressung
$\frac{2N}{3 \cdot B_y \cdot (B_x/2 - |e|)}$ (Kap. 11.4).

Im Beispiel liegt $e = 456/800 = 0.57$ m jenseits der Kernweite
$B_x/6 = 0.43$ m: gedrückt sind 2.19 m der 2.6 m, am Rand mit 332.1 kN/m². Die
Formel gilt, wenn das Moment um eine Achse wirkt. Klafft die Fuge unter beiden
Momenten, löst das Werkzeug das Gleichgewicht über der gedrückten Fläche
schrittweise; liegt die Resultierende ausserhalb der Sohle, gibt es kein
Gleichgewicht.
