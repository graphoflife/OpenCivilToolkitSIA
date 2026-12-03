---
erzeugt: 4f8f26ca7c54
art: formel
tags: [formel]
normstelle: "SIA 266:2015, 4.4.2.2, Gl. (22), Figur 13; SIA 266:2015, 4.2.2.1"
---
> [!info] Normstelle
> SIA 266:2015, 4.4.2.2, Gl. (22), Figur 13; SIA 266:2015, 4.2.2.1

*In der Herleitung: «Stockwerksverschiebung, Betrag»*

$$
v = \left(1 + \varphi\right) \cdot \left|\frac{6 \cdot M_{z1} \cdot h^{2} + 4 \cdot V \cdot h^{3}}{E_{xk} \cdot l_w^{3} \cdot t_w} + \frac{6 \cdot V \cdot h}{5 \cdot G_k \cdot l_w \cdot t_w}\right|
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\varphi$ | Endkriechwert | – | Zwischenwert |
| $M_{z1}$ | Moment in der Wandebene am Kopf des Pfeilers | kNm | Zwischenwert |
| $h$ | Höhe des Pfeilers | m | Zwischenwert |
| $V$ | Querkraft des Pfeilers | kN | Zwischenwert |
| $E_{xk}$ | Elastizitätsmodul der Wand | N/mm² | Zwischenwert |
| $l_w$ | Breite des Pfeilers | mm | Zwischenwert |
| $t_w$ | Dicke der Wand | mm | Zwischenwert |
| $G_k$ | Schubmodul der Wand | N/mm² | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  v &= \left(1 + \varphi\right) \cdot \left|\frac{6 \cdot M_{z1} \cdot h^{2} + 4 \cdot V \cdot h^{3}}{E_{xk} \cdot l_w^{3} \cdot t_w} + \frac{6 \cdot V \cdot h}{5 \cdot G_k \cdot l_w \cdot t_w}\right| \\
  &= \left(1 + 1.5\right) \cdot \left|\frac{6 \cdot 0\,\mathrm{kNm} \cdot \left(2.6\,\mathrm{m}\right)^{2} + 4 \cdot 15\,\mathrm{kN} \cdot \left(2.6\,\mathrm{m}\right)^{3}}{7000\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left(2000\,\mathrm{mm}\right)^{3} \cdot 150\,\mathrm{mm}} + \frac{6 \cdot 15\,\mathrm{kN} \cdot 2.6\,\mathrm{m}}{5 \cdot 2800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 2000\,\mathrm{mm} \cdot 150\,\mathrm{mm}}\right| \\
  &= 0.45\,\mathrm{mm}
\end{aligned}
$$

## Im Code

- [[opencivil.mauerwerk.gebrauch#Stockwerksverschiebung.stelle|Stockwerksverschiebung.stelle]]

## Themen

- [[Mauerwerk]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Wie weit sich der Kopf des Pfeilers gegen seinen Fuss verschiebt: die
Biegung unter $V$ und $M_{z1}$ und die Verformung auf Schub.

$M_{z1}$ ist das Moment am Kopf des Pfeilers. Es kommt aus der Scheibe:
dort ist es das Moment am Fuss weniger $V \cdot h$, denn dazwischen wirkt
nur die Querkraft.

- Ein Pfeiler, über dem keine Öffnung liegt, ist ein Kragarm:
  $M_z = V \cdot h$ und $M_{z1} = 0$.
- Hält der starre Teil über den Öffnungen die Köpfe fest, dreht er sie
  zurück, und $M_{z1}$ wirkt gegen $V \cdot h$. Ist der Pfeiler oben und
  unten eingespannt, ist $M_{z1} = -V \cdot h/2$: Gl. (22) gibt dann die
  Biegung $V h^3/(E_{xk} l_w^3 t_w)$, ein Viertel der des Kragarms.

- Biegung: Mit $I = t_w \cdot l_w^3/12$ geben $V h^3/(3 E I)$ und
  $M_{z1} h^2/(2 E I)$ zusammen
  $(4 V h^3 + 6 M_{z1} h^2)/(E_{xk} \cdot l_w^3 \cdot t_w)$.
- Schub: $1.2 \cdot V h/(G_k \cdot l_w \cdot t_w)$, 1.2 für das
  Rechteck.
- Der Faktor $(1 + \varphi)$ nimmt das Kriechen mit (4.2.2.1), und es
  zählen die Lasten einer Kombination des Gebrauchs, quasi-ständig.

Das Werkzeug nimmt je Pfeiler seine Breite als $l_w$ und seine Höhe bis
zum starren Teil über den Öffnungen als $h$. Verglichen wird mit dem
Richtwert der Tabelle 8, gemessen an der Höhe der Wand $h_w$:
$0.001 \cdot h_w$ bei normaler, $0.0003 \cdot h_w$ bei hoher Anforderung –
beides nach Vorgabe, nicht nachgeschlagen.

Beispiel: Ein Pfeiler 2 m breit, 2.6 m hoch und 150 mm dick, ein Kragarm
mit $V = 15$ kN, $E_{xk} = 7000$ und $G_k = 2800$ N/mm²: Biegung 0.126 mm,
Schub 0.056 mm, mit $(1 + 1.5)$ zusammen 0.45 mm gegen 0.78 mm.
