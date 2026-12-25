---
erzeugt: 53beca90724a
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Was Mörtel und Beton unter dieser Fläche tragen»*

$$
R_{B,d} = f_{Rd} \cdot A_{eff}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_{Rd}$ | – | N/mm² | Zwischenwert |
| $A_{eff}$ | – | mm² | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
R_{B,d} = f_{Rd} \cdot A_{eff} = 18.57\,\mathrm{N}/\mathrm{mm}^{2} \cdot 32400\,\mathrm{mm}^{2} = 601.5\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_holzfuss#Betonpressung.am_fuss|Betonpressung.am_fuss]]

## Themen

- [[Druck auf Mörtel und Beton]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Druck gilt als gleich verteilt über die Fläche, die wirklich drückt. Unter einer
Stütze ist das der Teil der Platte, der steif genug ist; unter einer Schwelle ihre
ganze Unterseite.
