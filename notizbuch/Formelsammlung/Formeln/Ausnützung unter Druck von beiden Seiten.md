---
erzeugt: 77aa6323a5cc
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Der gemeinsame Teil drückt von beiden Seiten, der Rest von einer»*

$$
\eta = \frac{F_{2,Ed}}{F_{B1,Rd}} + \frac{F_{1,Ed} - F_{2,Ed}}{F_{E1,Rd}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $F_{2,Ed}$ | – | kN | Zwischenwert |
| $F_{B1,Rd}$ | – | kN | [[Krafteinleitung von beiden Seiten]] |
| $F_{1,Ed}$ | – | kN | Zwischenwert |
| $F_{E1,Rd}$ | – | kN | [[Krafteinleitung, bis der Steg ausweicht]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\eta = \frac{F_{2,Ed}}{F_{B1,Rd}} + \frac{F_{1,Ed} - F_{2,Ed}}{F_{E1,Rd}} = \frac{100\,\mathrm{kN}}{266.2\,\mathrm{kN}} + \frac{207.4\,\mathrm{kN} - 100\,\mathrm{kN}}{343.6\,\mathrm{kN}} = 0.688
$$

## Im Code

- [[opencivil.verbindungen.nachweise_einleitung#Druckbeidseits._paar|Druckbeidseits._paar]]

## Themen

- [[Druck von beiden Seiten]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Drücken zwei Anschlüsse verschieden stark, geht der gemeinsame Teil quer durch
die Stütze: für ihn gilt [[Krafteinleitung von beiden Seiten]]. Was die eine
Seite mehr drückt, geht als Schub in den Steg, dafür gilt
[[Krafteinleitung, bis der Steg ausweicht]]. Drückt nur eine Seite, bleibt die
gewöhnliche Formel; drücken beide gleich, die für zwei. Dazwischen wird linear
zusammengezählt, nach Vorgabe.
