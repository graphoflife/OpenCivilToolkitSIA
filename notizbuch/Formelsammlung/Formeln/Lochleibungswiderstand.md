---
erzeugt: 59262a8c15ef
art: formel
tags: [formel]
normstelle: "SIA 263:2013, Tabelle 16, (76)"
---
> [!info] Normstelle
> SIA 263:2013, Tabelle 16, (76)

*In der Herleitung: «Steg des Trägers: Lochleibung längs des Stabs»*

$$
F_{b,Rd,w,x} = 0.85 \cdot \frac{e_{1,w,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $e_{1,w,x}$ | – | mm | Zwischenwert |
| $d_0$ | – | mm | Zwischenwert |
| $f_u$ | Zugfestigkeit | N/mm² | Vorgabe |
| $\gamma_{M2}$ | Widerstandsbeiwert für Verbindungsmittel und Nettoquerschnitt | – | Vorgabe |
| $d$ | – | mm | Zwischenwert |
| $t_w$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  F_{b,Rd,w,x} &= 0.85 \cdot \frac{e_{1,w,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} \\
  &= 89.5\,\mathrm{kN}
\end{aligned}
$$

## Gebraucht von

- [[Lochleibung in zwei Richtungen zusammen]]
- [[Lochleibung unter schräger Kraft]]

## Im Code

- [[opencivil.verbindungen.mittel.schraube#lochleibung_schreiben|lochleibung_schreiben]]

## Themen

- [[Lochleibung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Schraube drückt auf die Lochwand: das Loch weitet sich, bis das Blech vor
ihr ausreisst. Je weiter der Rand in Richtung der Kraft weg ist, desto mehr
trägt es, höchstens aber $2.4 \cdot f_u$. Meistens ist das dünnere Blech
massgebend, beim Fahnenblech oft der Steg des Trägers.
