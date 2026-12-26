---
erzeugt: 39931d4ef813
art: formel
tags: [formel]
normstelle: ["SIA 263:2013, Tabelle 16, (73)", "SIA 263:2013, Tabelle 16, (75)"]
---
> [!info] Normstellen
> SIA 263:2013, Tabelle 16, (73) · SIA 263:2013, Tabelle 16, (75)

*In der Herleitung: «Scherwiderstand einer Schraube, je Fuge»*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_{ub}$ | – | N/mm² | Zwischenwert |
| $A_s$ | – | mm² | Zwischenwert |
| $\gamma_{M2}$ | Widerstandsbeiwert für Verbindungsmittel und Nettoquerschnitt | – | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

## Gebraucht von

- [[Abscheren und Zug einer Schraube]]
- [[Scherwiderstand, abgemindert]]

## Im Code

- [[opencivil.verbindungen.mittel.schraube#abscheren_schreiben|abscheren_schreiben]]

## Themen

- [[Abscheren der Schrauben]]
- [[Schrauben]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Schraube wird in der Fuge zwischen den Blechen durchgeschert. Mit
$1/\sqrt{3}$ von $f_{ub}$ käme man auf 0.58, gerundet 0.6. Liegt das Gewinde
einer 10.9 in der Fuge, sind es nur 0.5: dieser Stahl ist spröder. In einem
Anschluss, der länger ist als $15 \cdot d$, bekommen die äusseren Schrauben
mehr als die inneren, und der Widerstand nimmt ab.
