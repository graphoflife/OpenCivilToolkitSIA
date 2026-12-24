---
erzeugt: c7e53b19f317
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 6.2.1.1, (88)"
---
> [!info] Normstelle
> SIA 265:2012, 6.2.1.1, (88)

*In der Herleitung: «Widerstand eines Stifts, alle Fugen zusammen»*

$$
R_d = 0.73 \cdot \eta_w \cdot k_{red} \cdot \Sigma k_\beta \cdot \sqrt{M_{u,k} \cdot f_{h,0,k} \cdot d}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\eta_w$ | Beiwert der Holzfeuchte | – | Vorgabe |
| $k_{red}$ | – | – | [[Beiwert mehrerer Stabdübel hintereinander]], Zwischenwert |
| $\Sigma k_\beta$ | – | – | [[Hilfswerte aller Scherfugen, ein Blech]], [[Hilfswerte aller Scherfugen, Holz an Holz]], [[Hilfswerte aller Scherfugen, mehrere Bleche]], [[Hilfswert der Scherfuge zweier Hölzer]] |
| $M_{u,k}$ | – | Nmm | [[Fliessmoment eines Stabdübels]] |
| $f_{h,0,k}$ | – | N/mm² | [[Lochleibungsfestigkeit längs der Faser]] |
| $d$ | Durchmesser der Stifte | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  R_d &= 0.73 \cdot \eta_w \cdot k_{red} \cdot \Sigma k_\beta \cdot \sqrt{M_{u,k} \cdot f_{h,0,k} \cdot d} \\
  &= 0.73 \cdot 1 \cdot 0.799 \cdot 4 \cdot \sqrt{69071\,\mathrm{Nmm} \cdot 27.42\,\mathrm{N}/\mathrm{mm}^{2} \cdot 12\,\mathrm{mm}} \\
  &= 11.12\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.mittel.stabduebel#stifttrag_schreiben|stifttrag_schreiben]]

## Themen

- [[Stabdübel im Holz]]
- [[Bolzen im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Stabdübel biegt sich, und das Holz unter ihm drückt sich ein. Darum steht
unter der Wurzel beides: sein Fliessmoment und die Festigkeit der Lochwand.
Verdoppelt man eines davon, wächst der Widerstand nur um 40 %. Mehr Fugen
bringen mehr: Zwei Bleche tragen mit denselben Stabdübeln fast doppelt so viel
wie eines, solange das Holz dazwischen dick genug bleibt.
