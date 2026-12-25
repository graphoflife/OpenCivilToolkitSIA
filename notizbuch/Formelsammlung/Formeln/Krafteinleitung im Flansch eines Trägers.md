---
erzeugt: c1e0905abcf4
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 4.6.2.1, (14)"
---
> [!info] Normstelle
> SIA 263:2013, 4.6.2.1, (14)

*In der Herleitung: «Der Flansch des Trägers, bis er fliesst»*

$$
F_{f,Rd} = b_{f} \cdot t_{f,T} \cdot f_{yd}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b_{f}$ | – | mm | [[Mittragende Breite eines Flanschs]], [[Mittragende Breite eines Flanschs an Rippen]] |
| $t_{f,T}$ | – | mm | Zwischenwert |
| $f_{yd}$ | Bemessungswert der Streckgrenze | N/mm² | [[Bemessungswert der Streckgrenze]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
F_{f,Rd} = b_{f} \cdot t_{f,T} \cdot f_{yd} = 106.5\,\mathrm{mm} \cdot 10.7\,\mathrm{mm} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 385.3\,\mathrm{kN}
$$

## Gebraucht von

- [[Flanschkraft auf Druck]]
- [[Flanschkraft auf Zug]]

## Im Code

- [[opencivil.verbindungen.arten.rahmenknoten#Rahmenknoten._stelle_schreiben|Rahmenknoten._stelle_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Stütze hält nur vor ihrem Steg richtig dagegen; aussen gibt ihr Flansch
nach. Vom Flansch des Trägers trägt darum nur ein Streifen, siehe
[[Mittragende Breite eines Flanschs]].
