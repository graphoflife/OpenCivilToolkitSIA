---
erzeugt: 1a9a732a9168
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 4.6.2.1, (14)"
---
> [!info] Normstelle
> SIA 263:2013, 4.6.2.1, (14)

*In der Herleitung: «Der Steg der Stütze und die beiden Rippen, bis sie fliessen»*

$$
F_{w,o,Rd} = b_{w,o} \cdot t_{w,S} \cdot f_{yd} + 2 \cdot \left(b_R - r_S\right) \cdot t_R \cdot f_{yd}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b_{w,o}$ | – | mm | [[Mittragende Breite am Ende eines Stegs]] |
| $t_{w,S}$ | – | mm | Zwischenwert |
| $f_{yd}$ | Bemessungswert der Streckgrenze | N/mm² | [[Bemessungswert der Streckgrenze]] |
| $b_R$ | Breite einer Rippe, ab dem Steg der Stütze | mm | Vorgabe |
| $r_S$ | – | mm | Zwischenwert |
| $t_R$ | Dicke der Rippen | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  F_{w,o,Rd} &= b_{w,o} \cdot t_{w,S} \cdot f_{yd,\text{S355}} + 2 \cdot \left(b_R - r_S\right) \cdot t_R \cdot f_{yd,\text{S355}} \\
  &= 80.7\,\mathrm{mm} \cdot 6.5\,\mathrm{mm} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} + 2 \cdot \left(90\,\mathrm{mm} - 18\,\mathrm{mm}\right) \cdot 10\,\mathrm{mm} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} \\
  &= 664.2\,\mathrm{kN}
\end{aligned}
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

Neben dem Steg fliessen auch die Rippen. Von ihrer Breite zählt nur, was auf dem
Flansch aufsteht: bei der Ausrundung ist die Ecke ausgespart.
