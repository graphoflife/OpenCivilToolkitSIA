---
erzeugt: 066c88b56a23
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Zug im Beton, ausgenützt»*

$$
\beta_N = \frac{N_{Ed,g}}{N_{Rd,c}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $N_{Ed,g}$ | – | kN | Zwischenwert |
| $N_{Rd,c}$ | – | kN | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\beta_N = \frac{N_{Ed,g}}{N_{Rd,c}} = \frac{35.5\,\mathrm{kN}}{69.2\,\mathrm{kN}} = 0.513
$$

## Gebraucht von

- [[Zug und Schub im Beton an einer Ankerplatte]]

## Im Code

- [[opencivil.verbindungen.nachweise_ankerplatte#BetonBeides.an_der_platte|BetonBeides.an_der_platte]]

## Themen

- [[Beton auf Zug und Schub]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Wie viel von dem, was der Beton allein auf Zug oder allein auf Schub trägt, die
Kombination braucht. Es zählt je die knappste der Arten, wie er versagt. Den
Stahl der Bolzen prüft ein eigener Nachweis: er versagt anders und wird nicht
mit dem Beton zusammengezählt.
