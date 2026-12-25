---
erzeugt: d7e0c177f3d0
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.3.4.3.2"
---
> [!info] Normstelle
> SIA 262:2025, 4.3.4.3.2

*In der Herleitung: «Was unter dem Holz drücken darf: Beton oder Mörtel»*

$$
f_{Rd} = \min\left[f_{cd};\ 0.6 \cdot f_{cd,m}\right]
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
  f_{Rd} &= \min\left[f_{cd};\ 0.6 \cdot f_{cd,m}\right] \\
  &= \min\left[20\,\mathrm{N}/\mathrm{mm}^{2};\ 0.6 \cdot 30.94\,\mathrm{N}/\mathrm{mm}^{2}\right] \\
  &= 18.57\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.mittel.unterlage#tragfaehig_schreiben|tragfaehig_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Unter der Schwelle drückt es überall gleich, bis an ihren Rand. Der Beton kann den
Druck nicht so verteilen wie unter einer einzelnen Platte mitten auf einem grossen
Block; darum zählt er ohne Erhöhung. Massgebend ist das Schwächere, Beton oder Mörtel.
