---
erzeugt: 137832fce589
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 6.1.4.3, Tabelle 18"
---
> [!info] Normstelle
> SIA 265:2012, 6.1.4.3, Tabelle 18

*In der Herleitung: «Lochleibungsfestigkeit längs der Faser, vorgebohrt»*

$$
f_{h,0,k} = 0.082 \cdot \left(1 - 0.01 \cdot d\right) \cdot \rho_k \quad \left(d\ \text{in}\ \mathrm{mm},\ \rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $d$ | Durchmesser der Stifte | mm | Vorgabe |
| $\rho_k$ | Rohdichte, 5%-Fraktil | kg/m³ | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  f_{h,0,k} &= 0.082 \cdot \left(1 - 0.01 \cdot d\right) \cdot \rho_k \\
  &= 0.082 \cdot \left(1 - 0.01 \cdot 12\right) \cdot 380 \\
  &= 27.42\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{in}\ \mathrm{mm},\ \rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

## Gebraucht von

- [[Holzdicke für vollen Widerstand]]
- [[Lochleibungsfestigkeit quer zur Faser]]
- [[Lochleibungsfestigkeit schräg zur Faser]]
- [[Mittelholz an Holz, volle Dicke]]
- [[Seitenholz an Holz, volle Dicke]]
- [[Tiefe des Blocks an Nägeln]]
- [[Verhältnis der Lochleibungsfestigkeiten zweier Hölzer]]
- [[Widerstand eines Stabdübels im Holz]]

## Im Code

- [[opencivil.verbindungen.mittel.stabduebel#_lochleibung_schreiben|_lochleibung_schreiben]]
- [[opencivil.verbindungen.nachweise_nagel#GenageltesHolz._tiefe|GenageltesHolz._tiefe]]

## Themen

- [[Stabdübel im Holz]]
- [[Bolzen im Holz]]
- [[Holz im Anschluss]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Druck, den die Lochwand im Holz aushält. Er wächst mit der Rohdichte und
nimmt mit dem Durchmesser etwas ab. Die Zahl gilt für vorgebohrte Löcher, mit
$d$ in mm und $\rho_k$ in kg/m³.
