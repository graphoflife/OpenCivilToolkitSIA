---
erzeugt: d276fe62cbe8
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.3.4.3.2"
---
> [!info] Normstelle
> SIA 262:2025, 4.3.4.3.2

*In der Herleitung: «Was im Verguss drücken darf: der Beton des Köchers oder der Verguss»*

$$
f_{Rd} = \min\left[f_{cd};\ 0.6 \cdot f_{cd,m}\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_{cd}$ | Bemessungswert der Betondruckfestigkeit | N/mm² | [[Bemessungswert der Betondruckfestigkeit]] |
| $f_{cd,m}$ | – | N/mm² | [[Druckfestigkeit eines Fugenmörtels]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
f_{Rd} = \min\left[f_{cd};\ 0.6 \cdot f_{cd,m}\right] = \min\left[20\,\mathrm{N}/\mathrm{mm}^{2};\ 0.6 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2}\right] = 12\,\mathrm{N}/\mathrm{mm}^{2}
$$

## Gebraucht von

- [[Druckwiderstand des Vergusses oben im Köcher]]
- [[Druckwiderstand unter dem Fuss einer Stütze im Köcher]]

## Im Code

- [[opencivil.verbindungen.nachweise_koecher#verguss_schreiben|verguss_schreiben]]

## Themen

- [[Druck unter dem Fuss der Stütze]]
- [[Druck der Stütze gegen den Köcher]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Verguss liegt als Fuge zwischen der Stütze und dem Köcher. Man darf ihm
höchstens 60 % seiner eigenen Festigkeit zumuten, und nie mehr, als der Beton
daneben trägt.
