---
erzeugt: d43ddc5538fe
art: formel
tags: [formel]
normstelle: "SIA 265:2012, Tabelle 41, (125)"
---
> [!info] Normstelle
> SIA 265:2012, Tabelle 41, (125)

*In der Herleitung: «Ab dieser Dicke trägt das zweite Holz voll»*

$$
t_{2,2} = 1.26 \cdot \left(\frac{1}{\sqrt{1 + \beta_f}} + 1\right) \cdot \sqrt{\frac{f_{u,k}}{f_{h,2,\alpha,k}}} \cdot \left(d\right)^{0.8} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,2,\alpha,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\beta_f$ | – | – | [[Verhältnis der Lochleibungsfestigkeiten zweier Hölzer]] |
| $f_{u,k}$ | Zugfestigkeit der Bolzen | N/mm² | Vorgabe |
| $f_{h,2,\alpha,k}$ | – | N/mm² | [[Lochleibungsfestigkeit schräg zur Faser]] |
| $d$ | Durchmesser der Stifte | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  t_{2,2} &= 1.26 \cdot \left(\frac{1}{\sqrt{1 + \beta_f}} + 1\right) \cdot \sqrt{\frac{f_{u,k}}{f_{h,2,\alpha,k}}} \cdot \left(d\right)^{0.8} \\
  &= 1.26 \cdot \left(\frac{1}{\sqrt{1 + 0.884}} + 1\right) \cdot \sqrt{\frac{800}{21.32}} \cdot \left(16\right)^{0.8} \\
  &= 122.6\,\mathrm{mm} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,2,\alpha,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.mittel.holz_an_holz#Holztrag._mit_knick_schreiben|Holztrag._mit_knick_schreiben]]

## Themen

- [[Bolzen im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Dasselbe wie beim Seitenholz, vom anderen Holz aus: ab dieser Dicke biegt sich
der Bolzen auch in ihm, und dickeres Holz bringt nichts mehr.
