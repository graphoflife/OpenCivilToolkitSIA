---
erzeugt: 169b393807aa
art: formel
tags: [formel]
normstelle: ["SIA 265:2012, Tabelle 42, (129)", "SIA 265:2012, Tabelle 42, (128)", "SIA 265:2012, Tabelle 42, (130)", "SIA 265:2012, Tabelle 42, (131)"]
---
> [!info] Normstellen
> SIA 265:2012, Tabelle 42, (129) · SIA 265:2012, Tabelle 42, (128) · SIA 265:2012, Tabelle 42, (130) · SIA 265:2012, Tabelle 42, (131)

*In der Herleitung: «Ab dieser Dicke trägt das Seitenholz voll»*

$$
t_{1,2} = 2.52 \cdot \sqrt{\frac{f_{u,k}}{f_{h,0,k}}} \cdot \left(d\right)^{0.8} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,0,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
$$

*In der Herleitung: «Ab dieser Dicke trägt das Holz voll»*

$$
t_{2,2} = 1.78 \cdot \sqrt{\frac{f_{u,k}}{f_{h,0,k}}} \cdot \left(d\right)^{0.8} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,0,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_{u,k}$ | Zugfestigkeit des Stabdübels | N/mm² | Vorgabe |
| $f_{h,0,k}$ | – | N/mm² | [[Lochleibungsfestigkeit längs der Faser]] |
| $d$ | Durchmesser der Stifte | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  t_{1,2} &= 2.52 \cdot \sqrt{\frac{f_{u,k}}{f_{h,0,k}}} \cdot \left(d\right)^{0.8} \\
  &= 2.52 \cdot \sqrt{\frac{360}{27.42}} \cdot \left(12\right)^{0.8} \\
  &= 66.7\,\mathrm{mm} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,0,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  t_{2,2} &= 1.78 \cdot \sqrt{\frac{f_{u,k}}{f_{h,0,k}}} \cdot \left(d\right)^{0.8} \\
  &= 1.78 \cdot \sqrt{\frac{400}{26.17}} \cdot \left(16\right)^{0.8} \\
  &= 63.9\,\mathrm{mm} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,0,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

## Gebraucht von

- [[Hilfswert eines Holzes zwischen zwei Blechen]]
- [[Hilfswert eines Mittelholzes]]
- [[Hilfswert eines Seitenholzes]]

## Im Code

- [[opencivil.verbindungen.mittel.stabduebel#Stifttrag.dicke_schreiben|Stifttrag.dicke_schreiben]]

## Themen

- [[Stabdübel im Holz]]
- [[Bolzen im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ab dieser Dicke bildet der Stabdübel sein Fliessgelenk im Holz, und mehr Holz
bringt nichts mehr. Ein kräftiger Stabdübel aus festem Stahl braucht mehr Holz,
um sich zu biegen, als ein schlanker.
