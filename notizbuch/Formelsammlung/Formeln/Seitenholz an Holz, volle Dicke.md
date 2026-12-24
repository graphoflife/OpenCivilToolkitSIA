---
erzeugt: f455dac5797d
art: formel
tags: [formel]
normstelle: ["SIA 265:2012, Tabelle 41, (120)", "SIA 265:2012, Tabelle 41, (124)"]
---
> [!info] Normstellen
> SIA 265:2012, Tabelle 41, (120) · SIA 265:2012, Tabelle 41, (124)

*In der Herleitung: «Ab dieser Dicke trägt das Seitenholz voll»*

$$
t_{1,2} = 1.26 \cdot \left(\sqrt{\frac{\beta_f}{1 + \beta_f}} + 1\right) \cdot \sqrt{\frac{f_{u,k}}{f_{h,1,0,k}}} \cdot \left(d\right)^{0.8} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,1,0,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\beta_f$ | – | – | [[Verhältnis der Lochleibungsfestigkeiten zweier Hölzer]] |
| $f_{u,k}$ | Zugfestigkeit der Bolzen | N/mm² | Vorgabe |
| $f_{h,1,0,k}$ | – | N/mm² | [[Lochleibungsfestigkeit längs der Faser]] |
| $d$ | Durchmesser der Stifte | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  t_{1,2} &= 1.26 \cdot \left(\sqrt{\frac{\beta_f}{1 + \beta_f}} + 1\right) \cdot \sqrt{\frac{f_{u,k}}{f_{h,1,0,k}}} \cdot \left(d\right)^{0.8} \\
  &= 1.26 \cdot \left(\sqrt{\frac{1}{1 + 1}} + 1\right) \cdot \sqrt{\frac{400}{26.17}} \cdot \left(16\right)^{0.8} \\
  &= 77.3\,\mathrm{mm} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,1,0,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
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

Ab dieser Dicke biegt sich der Bolzen auch im Seitenholz. Dickeres Holz bringt
dann nichts mehr: der Bolzen entscheidet.
