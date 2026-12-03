---
erzeugt: f31553ed2669
art: formel
tags: [formel]
normstelle: "SIA 266:2015, 4.4.2.2, Gl. (23), Figur 13; SIA 266:2015, 4.2.2.1"
---
> [!info] Normstelle
> SIA 266:2015, 4.4.2.2, Gl. (23), Figur 13; SIA 266:2015, 4.2.2.1

*In der Herleitung: «Randzugdehnung am Fuss»*

$$
\varepsilon_{x,max} = \left(1 + \varphi\right) \cdot \left(\frac{6 \cdot M_z}{E_{xk} \cdot l_w^{2} \cdot t_w} - \frac{N_x}{E_{xk} \cdot l_w \cdot t_w}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\varphi$ | Endkriechwert | – | Zwischenwert |
| $M_z$ | Moment in der Wandebene am Fuss, Betrag | kNm | Zwischenwert |
| $E_{xk}$ | Elastizitätsmodul der Wand | N/mm² | Zwischenwert |
| $l_w$ | Breite des Pfeilers | mm | Zwischenwert |
| $t_w$ | Dicke der Wand | mm | Zwischenwert |
| $N_x$ | Normalkraft am Fuss des Pfeilers | kN | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  \varepsilon_{x,max} &= \left(1 + \varphi\right) \cdot \left(\frac{6 \cdot M_z}{E_{xk} \cdot l_w^{2} \cdot t_w} - \frac{N_x}{E_{xk} \cdot l_w \cdot t_w}\right) \\
  &= \left(1 + 1.5\right) \cdot \left(\frac{6 \cdot 39\,\mathrm{kNm}}{7000\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left(2000\,\mathrm{mm}\right)^{2} \cdot 150\,\mathrm{mm}} - \frac{80\,\mathrm{kN}}{7000\,\mathrm{N}/\mathrm{mm}^{2} \cdot 2000\,\mathrm{mm} \cdot 150\,\mathrm{mm}}\right) \\
  &= 0.044\,\text{‰}
\end{aligned}
$$

## Im Code

- [[opencivil.mauerwerk.gebrauch#Randdehnung._dehnung|Randdehnung._dehnung]]

## Themen

- [[Mauerwerk]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Dehnung am gezogenen Rand des Pfeilers, in seiner Ebene und an seinem
Fuss, wo das Moment am grössten ist: die Dehnung aus dem Moment weniger der
Stauchung aus der Normalkraft, beide elastisch mit $E_{xk}$.

- Aus dem Moment: $M/(E \cdot W)$ mit $W = t_w \cdot l_w^2/6$, also
  $6 M/(E_{xk} \cdot l_w^2 \cdot t_w)$.
- Aus der Normalkraft: $N_x/(E_{xk} \cdot l_w \cdot t_w)$.
- $M_{z1} + V \cdot h$ ist das Moment am Fuss; die Scheibe gibt es dem
  Werkzeug direkt, als $M_z$.

Ist die Differenz nicht positiv, bleibt der Rand gedrückt. Der Faktor
$(1 + \varphi)$ nimmt das Kriechen mit (4.2.2.1). Richtwert der Tabelle 8:
1.0 ‰ bei normaler, 0.1 ‰ bei hoher Anforderung.
