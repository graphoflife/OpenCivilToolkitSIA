---
erzeugt: a7becbfd4f0e
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 6.1.4.4, (87)"
---
> [!info] Normstelle
> SIA 265:2012, 6.1.4.4, (87)

*In der Herleitung: «Fliessmoment des Stifts»*

$$
M_{u,k} = 0.3 \cdot f_{u,k} \cdot \left(d\right)^{2.6} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_{u,k}$ | Zugfestigkeit des Stabdübels | N/mm² | Vorgabe |
| $d$ | Durchmesser der Stifte | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  M_{u,k} &= 0.3 \cdot f_{u,k} \cdot \left(d\right)^{2.6} \\
  &= 0.3 \cdot 360 \cdot \left(12\right)^{2.6} \\
  &= 69071\,\mathrm{Nmm} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

## Gebraucht von

- [[Tiefe des Blocks an Nägeln]]
- [[Widerstand eines Stabdübels im Holz]]

## Im Code

- [[opencivil.verbindungen.mittel.stabduebel#stifttrag_schreiben|stifttrag_schreiben]]
- [[opencivil.verbindungen.nachweise_nagel#GenageltesHolz._tiefe|GenageltesHolz._tiefe]]

## Themen

- [[Stabdübel im Holz]]
- [[Bolzen im Holz]]
- [[Holz im Anschluss]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Das Moment, bei dem sich der Stabdübel im Holz krümmt und ein Fliessgelenk
bildet. Der Exponent 2.6 statt 3 kommt aus Versuchen: Dicke Stabdübel nützen
ihren Querschnitt weniger aus, weil sie sich vorher weniger verdrehen. Die Zahl
gilt mit $d$ in mm und $f_{u,k}$ in N/mm².
