---
erzeugt: 68f86cb28940
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.3.4.3.1"
---
> [!info] Normstelle
> SIA 262:2025, 4.3.4.3.1

*In der Herleitung: «Zugfestigkeit der Stäbe in der Fuge»*

$$
f_{s,F} = 0.8 \cdot f_{yd}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_{yd}$ | Bemessungswert der Fliessgrenze | N/mm² | [[Bemessungswert der Fliessgrenze]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
f_{s,F} = 0.8 \cdot f_{yd} = 0.8 \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 348\,\mathrm{N}/\mathrm{mm}^{2}
$$

## Gebraucht von

- [[Druck in einer Fuge mit Stäben]]
- [[Zug einer Lage neben der gedrückten Zone]]
- [[Zugwiderstand einer Lage in einer Fuge]]

## Im Code

- [[opencivil.verbindungen.nachweise_fuge#festigkeiten_schreiben|festigkeiten_schreiben]]

## Themen

- [[Normalkraft und Moment in der Fuge]]
- [[Schub in der Fuge]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Auch der Stahl zählt in einer Fuge nicht voll: er wird dort zugleich gezogen und
quer verschoben. Die Norm nimmt vier Fünftel.
