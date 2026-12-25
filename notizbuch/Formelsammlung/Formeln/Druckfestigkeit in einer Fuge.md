---
erzeugt: 21aafe8ed0ad
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.3.4.3.1"
---
> [!info] Normstelle
> SIA 262:2025, 4.3.4.3.1

*In der Herleitung: «Druckfestigkeit in der Fuge, mit dem schwächeren Beton»*

$$
f_{c,F} = 0.5 \cdot f_{cd}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_{cd}$ | Bemessungswert der Betondruckfestigkeit | N/mm² | [[Bemessungswert der Betondruckfestigkeit]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
f_{c,F} = 0.5 \cdot f_{cd} = 0.5 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} = 10\,\mathrm{N}/\mathrm{mm}^{2}
$$

## Gebraucht von

- [[Druckwiderstand einer Fuge]]
- [[Gedrückte Zone einer Fuge]]
- [[Schubwiderstand einer Fuge mit Stäben]]
- [[Zug der Stäbe aus Moment und Normalkraft in einer Fuge]]
- [[Zug einer Lage neben der gedrückten Zone]]

## Im Code

- [[opencivil.verbindungen.nachweise_fuge#festigkeiten_schreiben|festigkeiten_schreiben]]

## Themen

- [[Normalkraft und Moment in der Fuge]]
- [[Schub in der Fuge]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Eine Fuge ist schwächer als der Beton daneben: die Risse laufen dort zusammen, und
die Oberfläche ist nie überall gleich gut verbunden. Gerechnet wird darum mit der
Hälfte der Druckfestigkeit, und mit dem schwächeren der beiden Betone.
