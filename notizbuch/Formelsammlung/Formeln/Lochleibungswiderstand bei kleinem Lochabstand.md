---
erzeugt: 1854867daa6e
art: formel
tags: [formel]
normstelle: "SIA 263:2013, Tabelle 16, (76)"
---
> [!info] Normstelle
> SIA 263:2013, Tabelle 16, (76)

*In der Herleitung: «Steg des Trägers: Lochleibung quer zum Stab»*

$$
F_{b,Rd,w,z} = 0.85 \cdot \frac{p_{1,w,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $p_{1,w,z}$ | – | mm | Zwischenwert |
| $d_0$ | – | mm | Zwischenwert |
| $f_u$ | Zugfestigkeit | N/mm² | Vorgabe |
| $\gamma_{M2}$ | Widerstandsbeiwert für Verbindungsmittel und Nettoquerschnitt | – | Vorgabe |
| $d$ | – | mm | Zwischenwert |
| $t_w$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  F_{b,Rd,w,z} &= 0.85 \cdot \frac{p_{1,w,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{60\,\mathrm{mm} - 22\,\mathrm{mm} / 2}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} \\
  &= 109.7\,\mathrm{kN}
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

Stehen zwei Schrauben in Richtung der Kraft nahe hintereinander, begrenzt nicht
der Rand, sondern das Stück Blech zwischen den Löchern. Statt $e_1$ zählt dann
$p_1 - d_0/2$.
