---
erzeugt: 592856c90e36
art: formel
tags: [formel]
normstelle: "SIA 263:2013, Tabelle 16, (77)"
---
> [!info] Normstelle
> SIA 263:2013, Tabelle 16, (77)

$$
F_{t,Rd} = 0.9 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}}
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
F_{t,Rd} = 0.9 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.9 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 141.1\,\mathrm{kN}
$$

## Gebraucht von

- [[Abscheren und Zug einer Schraube]]

## Im Code

- [[opencivil.verbindungen.mittel.schraube#zug_schreiben|zug_schreiben]]

## Themen

- [[Schrauben]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Unter Zug reisst eine Schraube im Gewinde, wo sie am dünnsten ist. Es zählt
darum die Spannungsfläche des Gewindes und die Zugfestigkeit der Schraube, mit
einem Beiwert von 0.9. Der Kopf und die Mutter sind stärker, solange sie zur
Schraube passen.
