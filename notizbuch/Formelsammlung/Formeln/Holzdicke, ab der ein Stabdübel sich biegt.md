---
erzeugt: 5b2316bfe902
art: formel
tags: [formel]
normstelle: ["SIA 265:2012, Tabelle 42, (129)", "SIA 265:2012, Tabelle 42, (130)"]
---
> [!info] Normstellen
> SIA 265:2012, Tabelle 42, (129) · SIA 265:2012, Tabelle 42, (130)

*In der Herleitung: «Dünner bricht nur das Holz»*

$$
t_{1,1} = 0.89 \cdot \sqrt{\frac{f_{u,k}}{f_{h,\alpha,k}}} \cdot \left(d\right)^{0.8} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,\alpha,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_{u,k}$ | Zugfestigkeit des Stabdübels | N/mm² | Vorgabe |
| $f_{h,\alpha,k}$ | – | N/mm² | [[Lochleibungsfestigkeit schräg zur Faser]] |
| $d$ | Durchmesser der Stifte | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  t_{1,1} &= 0.89 \cdot \sqrt{\frac{f_{u,k}}{f_{h,\alpha,k}}} \cdot \left(d\right)^{0.8} \\
  &= 0.89 \cdot \sqrt{\frac{360}{25.14}} \cdot \left(12\right)^{0.8} \\
  &= 24.6\,\mathrm{mm} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,\alpha,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

## Gebraucht von

- [[Hilfswert eines dünnen Seitenholzes]]
- [[Hilfswert eines Seitenholzes]]

## Im Code

- [[opencivil.verbindungen.mittel.stabduebel#Stifttrag.dicke_schreiben|Stifttrag.dicke_schreiben]]

## Themen

- [[Stabdübel im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Bleibt das Holz unter dieser Dicke, bricht es, bevor sich der Stabdübel biegt.
Darüber verformt sich der Anschluss sichtbar, bevor er versagt: das will man.
