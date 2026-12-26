---
erzeugt: 49b0d3b1a09c
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «So hoch darf der gedrückte Streifen sein, um die Last herum»*

$$
y_{max} = 2 \cdot \left(r_c - \frac{M_{Ed}}{C_{Ed}}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $r_c$ | – | mm | Zwischenwert |
| $M_{Ed}$ | – | kNm | [[Moment an einer Ankerplatte]] |
| $C_{Ed}$ | – | kN | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
y_{max} = 2 \cdot \left(r_c - \frac{M_{Ed}}{C_{Ed}}\right) = 2 \cdot \left(210\,\mathrm{mm} - \frac{3.6\,\mathrm{kNm}}{200\,\mathrm{kN}}\right) = 384\,\mathrm{mm}
$$

## Gebraucht von

- [[Druckwiderstand unter einer Ankerplatte]]

## Im Code

- [[opencivil.verbindungen.nachweise_ankerplatte#Ankerplattendruck.an_der_platte|Ankerplattendruck.an_der_platte]]

## Themen

- [[Druck unter der Ankerplatte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Drückt die Normalkraft so stark, dass kein Bolzen zieht, liegt der Druck um den
Punkt, in dem sie nach dem Moment wirkt. Er reicht auf jede Seite gleich weit,
bis dorthin, wo er aussen endet.
