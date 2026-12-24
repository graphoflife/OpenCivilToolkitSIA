---
erzeugt: 7728e3115db2
art: formel
tags: [formel]
normstelle: "SIA 265:2012, Tabelle 41, (121)"
---
> [!info] Normstelle
> SIA 265:2012, Tabelle 41, (121)

*In der Herleitung: «Ab dieser Dicke trägt das Mittelholz voll»*

$$
t_{2,2} = \frac{2.52}{\sqrt{1 + \beta_f}} \cdot \sqrt{\frac{f_{u,k}}{f_{h,2,0,k}}} \cdot \left(d\right)^{0.8} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,2,0,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\beta_f$ | – | – | [[Verhältnis der Lochleibungsfestigkeiten zweier Hölzer]] |
| $f_{u,k}$ | Zugfestigkeit der Bolzen | N/mm² | Vorgabe |
| $f_{h,2,0,k}$ | – | N/mm² | [[Lochleibungsfestigkeit längs der Faser]] |
| $d$ | Durchmesser der Stifte | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  t_{2,2} &= \frac{2.52}{\sqrt{1 + \beta_f}} \cdot \sqrt{\frac{f_{u,k}}{f_{h,2,0,k}}} \cdot \left(d\right)^{0.8} \\
  &= \frac{2.52}{\sqrt{1 + 1}} \cdot \sqrt{\frac{400}{26.17}} \cdot \left(16\right)^{0.8} \\
  &= 64\,\mathrm{mm} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,2,0,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

## Gebraucht von

- [[Hilfswert eines Mittelholzes an Holz]]

## Im Code

- [[opencivil.verbindungen.mittel.holz_an_holz#Laschentrag.hilfswerte_schreiben|Laschentrag.hilfswerte_schreiben]]

## Themen

- [[Bolzen im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Das Mittelholz bekommt von beiden Seiten Kraft, der Bolzen drückt es in der
Mitte. Ist es dicker als dieses Mass, biegt er sich in ihm neben jeder Fuge.
