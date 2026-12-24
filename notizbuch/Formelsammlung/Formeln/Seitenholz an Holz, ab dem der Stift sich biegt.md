---
erzeugt: c69b08cffaaa
art: formel
tags: [formel]
normstelle: ["SIA 265:2012, Tabelle 41, (120)", "SIA 265:2012, Tabelle 41, (124)"]
---
> [!info] Normstellen
> SIA 265:2012, Tabelle 41, (120) · SIA 265:2012, Tabelle 41, (124)

*In der Herleitung: «Dünner bricht nur das Holz»*

$$
t_{1,1} = 0.44 \cdot \left(\sqrt{\frac{\beta_f}{1 + \beta_f}} + 1\right) \cdot \sqrt{\frac{f_{u,k}}{f_{h,1,\alpha,k}}} \cdot \left(d\right)^{0.8} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,1,\alpha,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\beta_f$ | – | – | [[Verhältnis der Lochleibungsfestigkeiten zweier Hölzer]] |
| $f_{u,k}$ | Zugfestigkeit der Bolzen | N/mm² | Vorgabe |
| $f_{h,1,\alpha,k}$ | – | N/mm² | [[Lochleibungsfestigkeit schräg zur Faser]] |
| $d$ | Durchmesser der Stifte | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  t_{1,1} &= 0.44 \cdot \left(\sqrt{\frac{\beta_f}{1 + \beta_f}} + 1\right) \cdot \sqrt{\frac{f_{u,k}}{f_{h,1,\alpha,k}}} \cdot \left(d\right)^{0.8} \\
  &= 0.44 \cdot \left(\sqrt{\frac{1.086}{1 + 1.086}} + 1\right) \cdot \sqrt{\frac{400}{19.67}} \cdot \left(16\right)^{0.8} \\
  &= 31.4\,\mathrm{mm} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,1,\alpha,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

## Gebraucht von

- [[Hilfswert eines Seitenholzes an Holz]]

## Im Code

- [[opencivil.verbindungen.mittel.holz_an_holz#Holztrag._mit_knick_schreiben|Holztrag._mit_knick_schreiben]]

## Themen

- [[Bolzen im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

In einem sehr dünnen Seitenholz bleibt der Bolzen gerade und drückt es auf der
ganzen Dicke zusammen. Ab dieser Dicke biegt er sich zum ersten Mal, im
Mittelholz. Der Hilfswert ist dort 60 % des vollen.
