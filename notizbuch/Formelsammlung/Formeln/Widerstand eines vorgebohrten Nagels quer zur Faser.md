---
erzeugt: a734488b8a4f
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 6.4.3.1.1, Tabelle 27"
---
> [!info] Normstelle
> SIA 265:2012, 6.4.3.1.1, Tabelle 27

*In der Herleitung: «Quer zur Faser»*

$$
R_{90,d} = 5.7 \cdot \sqrt{\rho_{k}} \cdot \left(d\right)^{1.7} \quad \left(d\ \text{in}\ \mathrm{mm},\ \rho_{k,\text{D30}}\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\rho_{k}$ | Rohdichte, 5%-Fraktil | kg/m³ | Vorgabe |
| $d$ | Durchmesser der Stifte | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  R_{90,d} &= 5.7 \cdot \sqrt{\rho_{k,\text{D30}}} \cdot \left(d\right)^{1.7} \\
  &= 5.7 \cdot \sqrt{530} \cdot \left(6\right)^{1.7} \\
  &= 2760\,\mathrm{N} \quad \left(d\ \text{in}\ \mathrm{mm},\ \rho_{k,\text{D30}}\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

## Gebraucht von

- [[Widerstand eines Nagels schräg zur Faser]]

## Im Code

- [[opencivil.verbindungen.mittel.nagel#nageltrag_schreiben|nageltrag_schreiben]]

## Themen

- [[Nägel im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Quer zur Faser gibt das Holz unter dem Nagel eher nach, darum ist der Beiwert
kleiner als längs. Wie längs steigt der Widerstand mit $\sqrt{\rho_k}$.
