---
erzeugt: 703b7a38fed3
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 4.2.2.2, (11)"
---
> [!info] Normstelle
> SIA 265:2012, 4.2.2.2, (11)

*In der Herleitung: «Was die Kontaktfläche trägt, quer zur Faser gedrückt»*

$$
R_{c,90,d} = \eta_w \cdot f_{c,90,d} \cdot b_K \cdot l_K
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\eta_w$ | Beiwert der Holzfeuchte | – | Vorgabe |
| $f_{c,90,d}$ | Bemessungswert der Druckfestigkeit quer zur Faser | N/mm² | Zwischenwert, Vorgabe |
| $b_K$ | – | mm | Zwischenwert |
| $l_K$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
R_{c,90,d} = \eta_w \cdot f_{c,90,d} \cdot b_K \cdot l_K = 1 \cdot 2.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 140\,\mathrm{mm} = 49\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_druck#Querdruck|Querdruck._tabelle]]
- [[opencivil.verbindungen.nachweise_vollgewinde#Fugendruck.an_schrauben|Fugendruck.an_schrauben]]

## Themen

- [[Druck zwischen den Hölzern]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Quer zur Faser wirkt Holz wie ein Bündel Röhrchen, das man flach drückt. Es
bricht nicht, es gibt nach; der Wert begrenzt, wie weit. Geht das Holz neben der
Fläche weiter, spannen sich die Fasern dort wie Seile und helfen mit.
