---
erzeugt: 14b3d41f914b
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 6.6.2.4"
---
> [!info] Normstelle
> SIA 263:2013, 6.6.2.4

*In der Herleitung: «Auf Druck überträgt der Flansch»*

$$
H_{D,Rd} = \min\left[F_{w,Rd};\ F_{f,Rd};\ F_{D,Rd}\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $F_{w,Rd}$ | – | kN | [[Krafteinleitung ohne Rippen]], [[Krafteinleitung mit Rippen]] |
| $F_{f,Rd}$ | – | kN | [[Krafteinleitung im Flansch eines Trägers]] |
| $F_{D,Rd}$ | – | kN | [[Krafteinleitung, bis der Steg ausweicht]], [[Knicken eines Rippenpaars]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  H_{D,Rd} &= \min\left[F_{w,Rd};\ F_{f,Rd};\ F_{D,Rd}\right] \\
  &= \min\left[243.3\,\mathrm{kN};\ 385.3\,\mathrm{kN};\ 199.8\,\mathrm{kN}\right] \\
  &= 199.8\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.arten.rahmenknoten#Rahmenknoten._stelle_schreiben|Rahmenknoten._stelle_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Drei Dinge können am gedrückten Flansch zuerst nachgeben: der Steg der Stütze
fliesst, der Flansch des Trägers fliesst neben dem Steg, oder der Steg der
Stütze weicht seitlich aus. Das kleinste gilt.
