---
erzeugt: 2ac367613d29
art: formel
tags: [formel]
normstelle: "SIA 267:2013, 8.4.4.5; Kap. 11.4"
---
> [!info] Normstelle
> SIA 267:2013, 8.4.4.5; Kap. 11.4

*In der Herleitung: «Kleinste Pressung»*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}}
$$

*In der Herleitung: «Kleinste Pressung»*

$$
\sigma_{N,min} = \frac{N_d}{B_x \cdot B_y} - \frac{6 \cdot \left|M_{x,S}\right|}{B_y \cdot B_x^{2}} - \frac{6 \cdot \left|M_{y,S}\right|}{B_x \cdot B_y^{2}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $N_S$ | – | kN/m | Zwischenwert, [[Normalkraft an der Sohle]] |
| $B$ | Breite der Sohle | m | [[Breite der Sohle einer Winkelstützmauer]], [[Breite der Sohle einer Schwergewichtsmauer]], Vorgabe |
| $M_S$ | – | kNm/m | Zwischenwert, [[Moment an der Sohle]] |
| $N_d$ | – | kN | Zwischenwert |
| $B_x$ | Länge der Sohle in x | m | Vorgabe |
| $B_y$ | Länge der Sohle in y | m | Vorgabe |
| $M_{x,S}$ | – | kNm | [[Moment an der Sohle]], Zwischenwert |
| $M_{y,S}$ | – | kNm | [[Moment an der Sohle]], Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{336.8\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} - \frac{6 \cdot \left|40.7\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 83.2\,\mathrm{kN}/\mathrm{m}^{2}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  \sigma_{N,min} &= \frac{N_d}{B_x \cdot B_y} - \frac{6 \cdot \left|M_{x,S}\right|}{B_y \cdot B_x^{2}} - \frac{6 \cdot \left|M_{y,S}\right|}{B_x \cdot B_y^{2}} \\
  &= \frac{1300\,\mathrm{kN}}{2.6\,\mathrm{m} \cdot 2.2\,\mathrm{m}} - \frac{6 \cdot \left|99\,\mathrm{kNm}\right|}{2.2\,\mathrm{m} \cdot \left(2.6\,\mathrm{m}\right)^{2}} - \frac{6 \cdot \left|56\,\mathrm{kNm}\right|}{2.6\,\mathrm{m} \cdot \left(2.2\,\mathrm{m}\right)^{2}} \\
  &= 160.6\,\mathrm{kN}/\mathrm{m}^{2}
\end{aligned}
$$

## Im Code

- [[opencivil.fundament.herleitung#pressung_schreiben|pressung_schreiben]]

## Themen

- [[Stützmauer]]
- [[Fundament]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Das Gegenstück zur [[Grösste Pressung im Kern|grössten Pressung]]: an der
gegenüberliegenden Ecke zieht die Trapezformel die Anteile der Momente ab. Im
Beispiel bleiben dort 160.6 kN/m², gegenüber 293.9 kN/m² an der anderen Ecke;
am Streifen $200/1.2 - 6 \cdot 16/1.2^2 = 100$ kN/m².

Solange sie positiv bleibt, drückt die ganze Sohle, und die Formel gilt. Bei
null liegt die Resultierende genau auf dem Rand des Kerns; darunter wäre es
Zug, den der Boden nicht aufnimmt. Dann klafft die Fuge, das Werkzeug rechnet
mit der [[Grösste Pressung bei klaffender Fuge|klaffenden Fuge]], und die
kleinste Pressung ist null. Dass es im Gebrauch nicht so weit kommt, prüft die
[[Ausmitte, bezogen auf den Kern des Rechtecks|Ausmitte im Kern]].
