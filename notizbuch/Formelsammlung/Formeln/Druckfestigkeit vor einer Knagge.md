---
erzeugt: 852f75735beb
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.3.4.3.2"
---
> [!info] Normstelle
> SIA 262:2025, 4.3.4.3.2

*In der Herleitung: «Was vor der Knagge drücken darf: Beton oder Verguss, ohne Erhöhung»*

$$
f_{K,Rd} = \min\left[f_{cd};\ 0.6 \cdot f_{cd,m}\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_{cd}$ | Bemessungswert der Betondruckfestigkeit | N/mm² | [[Bemessungswert der Betondruckfestigkeit]] |
| $f_{cd,m}$ | – | N/mm² | [[Druckfestigkeit eines Fugenmörtels]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  f_{K,Rd} &= \min\left[f_{cd};\ 0.6 \cdot f_{cd,m}\right] \\
  &= \min\left[20\,\mathrm{N}/\mathrm{mm}^{2};\ 0.6 \cdot 30.94\,\mathrm{N}/\mathrm{mm}^{2}\right] \\
  &= 18.57\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.arten.stuetzenfuss#Stuetzenfuss|Stuetzenfuss._knagge_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Wie unter der Platte entscheidet die schwächere Schicht, Beton oder Verguss. Eine
Erhöhung gibt es hier nicht: nach oben endet der Beton gleich über der Knagge,
und der Druck kann sich dorthin nicht ausbreiten.
