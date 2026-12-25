---
erzeugt: d4d4433b974d
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 6.1.4.3, Tabelle 18"
---
> [!info] Normstelle
> SIA 265:2012, 6.1.4.3, Tabelle 18

*In der Herleitung: «Lochleibungsfestigkeit längs der Faser, nicht vorgebohrt»*

$$
f_{h,k} = 0.082 \cdot \left(d\right)^{-0.3} \cdot \rho_k \quad \left(d\ \text{in}\ \mathrm{mm},\ \rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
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
  f_{h,k} &= 0.082 \cdot \left(d\right)^{-0.3} \cdot \rho_k \\
  &= 0.082 \cdot \left(4\right)^{-0.3} \cdot 380 \\
  &= 20.6\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{in}\ \mathrm{mm},\ \rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

## Gebraucht von

- [[Tiefe des Blocks an Nägeln]]

## Im Code

- [[opencivil.verbindungen.nachweise_nagel#GenageltesHolz._tiefe|GenageltesHolz._tiefe]]

## Themen

- [[Holz im Anschluss]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein eingeschlagener Nagel hat das Holz neben sich schon gespalten und verdrängt.
Darum hält es weniger als mit einem gebohrten Loch, und dicke Nägel verlieren
mehr.
