---
erzeugt: 3aefcd112aee
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Fahnenblech: Biegung in der Lochreihe»*

$$
M_{Rd,net} = \frac{0.9 \cdot f_u \cdot W_{net}}{\gamma_{M2}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_u$ | Zugfestigkeit | N/mm² | Vorgabe |
| $W_{net}$ | – | cm³ | Zwischenwert |
| $\gamma_{M2}$ | Widerstandsbeiwert für Verbindungsmittel und Nettoquerschnitt | – | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
M_{Rd,net} = \frac{0.9 \cdot f_u \cdot W_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 50.6\,\mathrm{cm}^{3}}{1.25} = 18.57\,\mathrm{kNm}
$$

## Im Code

- [[opencivil.verbindungen.nachweise#Lochriss._lochreihe|Lochriss._lochreihe]]

## Themen

- [[Riss durch die Löcher]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Liegt das Gelenk an der Naht oder in den Schrauben, biegt das Moment das Blech
auch in der Lochreihe. $W_{net}$ ist elastisch und ohne die Löcher gerechnet.
Die Norm gibt dafür keine eigene Formel; die Form ist der des Zugs
nachgebildet, nach Vorgabe ([[Annahmen]]).
