---
erzeugt: 26d81533ed9b
art: formel
tags: [formel]
normstelle: "SIA 263:2013, Tabelle 16, (76)"
---
> [!info] Normstelle
> SIA 263:2013, Tabelle 16, (76)

*In der Herleitung: «Schlitzblech: Lochleibung längs des Stabs»*

$$
F_{b,Rd,p,x} = 2.4 \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_u$ | Zugfestigkeit | N/mm² | Vorgabe |
| $\gamma_{M2}$ | Widerstandsbeiwert für Verbindungsmittel und Nettoquerschnitt | – | Vorgabe |
| $d$ | – | mm | Zwischenwert |
| $t_p$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
F_{b,Rd,p,x} = 2.4 \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p = 2.4 \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 12\,\mathrm{mm} \cdot 8\,\mathrm{mm} = 94\,\mathrm{kN}
$$

## Gebraucht von

- [[Lochleibung unter schräger Kraft]]

## Im Code

- [[opencivil.verbindungen.mittel.schraube#lochleibung_schreiben|lochleibung_schreiben]]

## Themen

- [[Lochleibung]]
- [[Steg von beiden Seiten]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Am Rand des Schlitzblechs stehen die Stabdübel meist weit genug, dass nicht der
Rand begrenzt, sondern die Lochwand selbst. Mehr als $2.4 \cdot f_u$ trägt sie
nicht. Steht der Rand näher, gilt [[Lochleibungswiderstand]].
