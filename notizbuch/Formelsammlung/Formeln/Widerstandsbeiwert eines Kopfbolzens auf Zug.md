---
erzeugt: 8f1b008fad57
art: formel
tags: [formel]
normstelle: "SN EN 1992-4, 7.2.1.3, aus zweiter Hand"
---
> [!info] Normstelle
> SN EN 1992-4, 7.2.1.3, aus zweiter Hand

*In der Herleitung: «Widerstandsbeiwert des Bolzens auf Zug»*

$$
\gamma_{Ms} = \max\left[1.2 \cdot \frac{f_{u,B}}{f_{y,B}};\ 1.4\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_{u,B}$ | Zugfestigkeit der Bolzen | N/mm² | Vorgabe |
| $f_{y,B}$ | Streckgrenze der Bolzen | N/mm² | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\gamma_{Ms} = \max\left[1.2 \cdot \frac{f_{u,B}}{f_{y,B}};\ 1.4\right] = \max\left[1.2 \cdot \frac{450\,\mathrm{N}/\mathrm{mm}^{2}}{350\,\mathrm{N}/\mathrm{mm}^{2}};\ 1.4\right] = 1.54
$$

## Gebraucht von

- [[Zugwiderstand eines Kopfbolzens]]

## Im Code

- [[opencivil.verbindungen.mittel.kopfbolzen#stahl_schreiben|stahl_schreiben]]

## Themen

- [[Stahl der Kopfbolzen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Schaft wird gegen seine Zugfestigkeit geprüft. Liegt sie weit über der
Streckgrenze, wird der Beiwert grösser, damit der Bolzen unter der
Bemessungslast nicht fliesst.
