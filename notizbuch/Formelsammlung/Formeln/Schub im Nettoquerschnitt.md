---
erzeugt: cad983d2841a
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 6.2.4.3, (82)"
---
> [!info] Normstelle
> SIA 263:2013, 6.2.4.3, (82)

*In der Herleitung: «Steg des Trägers: Schub durch die Lochreihe»*

$$
V_{Rd,w,v} = \frac{0.9 \cdot f_u \cdot A_{v,w,v}}{\sqrt{3} \cdot \gamma_{M2}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_u$ | Zugfestigkeit | N/mm² | Vorgabe |
| $A_{v,w,v}$ | – | mm² | [[Nettofläche einer Risslinie]] |
| $\gamma_{M2}$ | Widerstandsbeiwert für Verbindungsmittel und Nettoquerschnitt | – | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
V_{Rd,w,v} = \frac{0.9 \cdot f_u \cdot A_{v,w,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1509\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 320\,\mathrm{kN}
$$

## Gebraucht von

- [[Ausnützung, linear zusammengezählt]]

## Im Code

- [[opencivil.verbindungen.nachweise#Lochriss._riss|Lochriss._riss]]

## Themen

- [[Riss durch die Löcher]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Steg oder das Blech reisst lotrecht durch die Löcher. Gerechnet wird mit
$f_u$ auf der Fläche ohne die Löcher, und $1/\sqrt{3}$ macht aus der
Zugfestigkeit eine auf Schub.
