---
erzeugt: f725acf40315
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 5.2.5.6, (108)"
---
> [!info] Normstelle
> SIA 262:2025, 5.2.5.6, (108)

*In der Herleitung: «Verankerungslänge eines geraden Stabs»*

$$
l_{bd} = \max\left[50 \cdot 1.0 \cdot \varnothing_A \cdot \left(\frac{f_{yd}}{435}\right)^{3/2} \cdot \left(\frac{25}{f_{ck}}\right)^{1/2} \cdot \left(\frac{\varnothing_A}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot \varnothing_A}{c_d}\right)^{1/2};\ 10 \cdot \varnothing_A\right] \quad \left(\varnothing_A\ \text{in}\ \mathrm{mm},\ f_{yd}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ c_d\ \text{in}\ \mathrm{mm}\right)
$$

*In der Herleitung: «Verankerungslänge eines geraden Stabs»*

$$
l_{bd} = \max\left[50 \cdot 1.2 \cdot \varnothing \cdot \left(\frac{\sigma_{sd}}{435}\right)^{3/2} \cdot \left(\frac{25}{f_{ck}}\right)^{1/2} \cdot \left(\frac{\varnothing}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot \varnothing}{c_d}\right)^{1/2};\ 10 \cdot \varnothing\right] \quad \left(\varnothing\ \text{in}\ \mathrm{mm},\ \sigma_{sd}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ c_d\ \text{in}\ \mathrm{mm}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\varnothing_A$ | Durchmesser des gerippten Stabs | mm | Vorgabe |
| $f_{yd}$ | Bemessungswert der Fliessgrenze | N/mm² | [[Bemessungswert der Fliessgrenze]] |
| $f_{ck}$ | Charakteristische Zylinderdruckfestigkeit | N/mm² | Vorgabe |
| $c_d$ | – | mm | [[Rechnerische Überdeckung für die Verankerung]] |
| $\varnothing$ | Durchmesser der Stäbe des Zugbands | mm | Vorgabe |
| $\sigma_{sd}$ | – | N/mm² | [[Stahlspannung in einem Zugband]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  l_{bd} &= \max\left[50 \cdot 1.0 \cdot \varnothing_A \cdot \left(\frac{f_{yd}}{435}\right)^{3/2} \cdot \left(\frac{25}{f_{ck}}\right)^{1/2} \cdot \left(\frac{\varnothing_A}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot \varnothing_A}{c_d}\right)^{1/2};\ 10 \cdot \varnothing_A\right] \\
  &= \max\left[50 \cdot 1.0 \cdot 20 \cdot \left(\frac{435}{435}\right)^{3/2} \cdot \left(\frac{25}{30}\right)^{1/2} \cdot \left(\frac{20}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot 20}{55}\right)^{1/2};\ 10 \cdot 20\right] \\
  &= 674\,\mathrm{mm} \quad \left(\varnothing_A\ \text{in}\ \mathrm{mm},\ f_{yd}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ c_d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  l_{bd} &= \max\left[50 \cdot 1.2 \cdot \varnothing \cdot \left(\frac{\sigma_{sd}}{435}\right)^{3/2} \cdot \left(\frac{25}{f_{ck}}\right)^{1/2} \cdot \left(\frac{\varnothing}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot \varnothing}{c_d}\right)^{1/2};\ 10 \cdot \varnothing\right] \\
  &= \max\left[50 \cdot 1.2 \cdot 14 \cdot \left(\frac{318}{435}\right)^{3/2} \cdot \left(\frac{25}{30}\right)^{1/2} \cdot \left(\frac{14}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot 14}{29}\right)^{1/2};\ 10 \cdot 14\right] \\
  &= 363\,\mathrm{mm} \quad \left(\varnothing\ \text{in}\ \mathrm{mm},\ \sigma_{sd}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ c_d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

## Gebraucht von

- [[Aufgebogener Schenkel]]
- [[Stosslänge nach Näherungsstufe 2]]
- [[Verankerungslänge mit Endhaken]]

## Im Code

- [[opencivil.nachweis.verankerung#schreiben|schreiben]]

## Themen

- [[Anker auf Zug]]
- [[Länge der Stäbe]]
- [[Verankerung des Zugbands]]
- [[Verankerung der Stäbe unten]]
- [[Fundament]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Wie lang ein gerader Stab im Beton stecken muss, bis er seine Kraft über
den Verbund abgegeben hat (SIA 262:2025, 5.2.5.6, (108)). Die Gleichung
geht von $50 \cdot \varnothing$ aus und passt an: mehr Spannung im Stab
braucht überproportional mehr Länge, mit dem Exponenten 3/2; festerer Beton
weniger; dicke Stäbe je Durchmesser etwas mehr; eine grössere
[[Rechnerische Überdeckung für die Verankerung|rechnerische Überdeckung]]
$c_d$ hält das Spalten auf und verkürzt. Sie ist empirisch: $\varnothing$
und $c_d$ in mm, Spannungen in N/mm².

Das Fundament verankert die volle Fliesskraft, $\sigma_{sd} = f_{yd}$. Die
untere Bewehrung liegt nah an der Unterseite und hat damit gute
Verbundbedingungen: $k_{cp} = 1.0$. Im Beispiel, Ø 16 in C30/37 mit
$c_d = 50$ mm: $l_{bd} = 469$ mm, gut $29 \cdot \varnothing$.
