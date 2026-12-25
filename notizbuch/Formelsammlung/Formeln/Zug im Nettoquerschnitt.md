---
erzeugt: 25801e8a27ad
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 5.1.2.1, (39)"
---
> [!info] Normstelle
> SIA 263:2013, 5.1.2.1, (39)

*In der Herleitung: «Schlitzblech: Zug in der Lochreihe»*

$$
N_{Rd,net} = \frac{0.9 \cdot f_u \cdot A_{net}}{\gamma_{M2}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_u$ | Zugfestigkeit | N/mm² | Vorgabe |
| $A_{net}$ | – | mm² | Zwischenwert |
| $\gamma_{M2}$ | Widerstandsbeiwert für Verbindungsmittel und Nettoquerschnitt | – | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
N_{Rd,net} = \frac{0.9 \cdot f_u \cdot A_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1128\,\mathrm{mm}^{2}}{1.25} = 414.2\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise#Lochriss._lochreihe|Lochriss._lochreihe]]
- [[opencivil.verbindungen.nachweise#Lochriss._riss|Lochriss._riss]]
- [[opencivil.verbindungen.nachweise_stoss#Flanschzug.fall|Flanschzug.fall]]

## Themen

- [[Riss durch die Löcher]]
- [[Zug im Flansch am Stoss]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

In der Lochreihe fehlt das Blech der Löcher. Dort darf die Spannung bis nahe an
$f_u$ gehen, weil nur ein kurzes Stück fliesst; die 0.9 deckt die Spitzen am
Lochrand.
