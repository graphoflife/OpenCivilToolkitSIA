---
erzeugt: 71f1f4c46c4c
art: formel
tags: [formel]
normstelle: "SIA 267:2013, 8.4.4.5; Kap. 11.4"
---
> [!info] Normstelle
> SIA 267:2013, 8.4.4.5; Kap. 11.4

*In der Herleitung: «Grösste Pressung»*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}}
$$

*In der Herleitung: «Grösste Pressung»*

$$
\sigma_{N,max} = \frac{N_d}{B_x \cdot B_y} + \frac{6 \cdot \left|M_{x,S}\right|}{B_y \cdot B_x^{2}} + \frac{6 \cdot \left|M_{y,S}\right|}{B_x \cdot B_y^{2}}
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
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{336.8\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} + \frac{6 \cdot \left|40.7\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 134.1\,\mathrm{kN}/\mathrm{m}^{2}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  \sigma_{N,max} &= \frac{N_d}{B_x \cdot B_y} + \frac{6 \cdot \left|M_{x,S}\right|}{B_y \cdot B_x^{2}} + \frac{6 \cdot \left|M_{y,S}\right|}{B_x \cdot B_y^{2}} \\
  &= \frac{1300\,\mathrm{kN}}{2.6\,\mathrm{m} \cdot 2.2\,\mathrm{m}} + \frac{6 \cdot \left|99\,\mathrm{kNm}\right|}{2.2\,\mathrm{m} \cdot \left(2.6\,\mathrm{m}\right)^{2}} + \frac{6 \cdot \left|56\,\mathrm{kNm}\right|}{2.6\,\mathrm{m} \cdot \left(2.2\,\mathrm{m}\right)^{2}} \\
  &= 293.9\,\mathrm{kN}/\mathrm{m}^{2}
\end{aligned}
$$

## Im Code

- [[opencivil.fundament.herleitung#pressung_schreiben|pressung_schreiben]]

## Themen

- [[Stützmauer]]
- [[Fundament]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein steifes Fundament drückt eben in den Boden, und die Pressung darunter ist
eine Ebene: gleichmässig $N/A$, dazu je Moment ein Anteil, der linear über die
Sohle wächst – wie die Spannung in einem Querschnitt unter Druck und Biegung
(SIA 267:2013, 8.4.4.5; Kap. 11.4). An der Ecke, gegen die beide Momente
drücken, ist sie am grössten, im Beispiel $227.3 + 39.9 + 26.7 = 293.9$ kN/m².

Das gilt, solange die Resultierende im Kern liegt und die ganze Sohle drückt;
sonst klafft die Fuge ([[Grösste Pressung bei klaffender Fuge]]). Ob das
Fundament steif genug ist, sagt die [[Relative Steifigkeit]]. Mit der Last der
Stütze allein gibt die Formel die Pressung für den Beton, mit $N_S$ samt
Gewicht die für den Boden.
