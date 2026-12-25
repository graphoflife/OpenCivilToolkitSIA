---
erzeugt: 7e2be93dcaad
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.3.4.3.2"
---
> [!info] Normstelle
> SIA 262:2025, 4.3.4.3.2

*In der Herleitung: «Was unter der Platte drücken darf: Beton oder Mörtel»*

$$
f_{Rd} = \min\left[k_c \cdot f_{cd};\ 0.6 \cdot f_{cd,m}\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $k_c$ | – | – | [[Beiwert der örtlichen Pressung]] |
| $f_{cd}$ | Bemessungswert der Betondruckfestigkeit | N/mm² | [[Bemessungswert der Betondruckfestigkeit]] |
| $f_{cd,m}$ | – | N/mm² | [[Druckfestigkeit eines Fugenmörtels]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  f_{Rd} &= \min\left[k_c \cdot f_{cd};\ 0.6 \cdot f_{cd,m}\right] \\
  &= \min\left[1.667 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2};\ 0.6 \cdot 30.94\,\mathrm{N}/\mathrm{mm}^{2}\right] \\
  &= 18.57\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

## Gebraucht von

- [[Wirksamer Überstand eines Blechs]]
- [[Wirksamer Überstand von Flansch und Lagerplatte]]

## Im Code

- [[opencivil.verbindungen.mittel.unterlage#tragfaehig_schreiben|tragfaehig_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Zwei Schichten liegen übereinander, die schwächere entscheidet. Der Beton trägt
unter einer kleinen Fläche mehr als sonst, weil der Beton daneben ihn hält
([[Beiwert der örtlichen Pressung]]). Eine Mörtelfuge erreicht nur 60 % ihrer
Festigkeit.
