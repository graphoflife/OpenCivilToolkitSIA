---
erzeugt: 36a87d1d9be3
art: formel
tags: [formel]
normstelle: "SIA 265:2012, Anhang D.2, (140)"
---
> [!info] Normstelle
> SIA 265:2012, Anhang D.2, (140)

*In der Herleitung: «Davon reisst das Holz auf»*

$$
F_{t,90,Ed} = \left(1 - 3 \cdot \left(a/h\right)^{2} + 2 \cdot \left(a/h\right)^{3}\right) \cdot F_{90,Ed}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $a/h$ | – | – | [[Lage eines Queranschlusses in der Höhe]] |
| $F_{90,Ed}$ | – | kN | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  F_{t,90,Ed} &= \left(1 - 3 \cdot \left(a/h\right)^{2} + 2 \cdot \left(a/h\right)^{3}\right) \cdot F_{90,Ed} \\
  &= \left(1 - 3 \cdot \left(0.4\right)^{2} + 2 \cdot \left(0.4\right)^{3}\right) \cdot 21\,\mathrm{kN} \\
  &= 13.63\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_holz#queranschluss|queranschluss]]

## Themen

- [[Querzug im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Hängt eine Kraft quer zur Faser an Stabdübeln, zieht sie das Holz darüber von
jenem darunter weg. Der Anteil, der als Zug quer zur Faser wirkt, hängt nur
davon ab, wie weit die Stabdübel in die Höhe reichen: am Rand fast alles, bei
70 % der Höhe noch gut ein Fünftel.

Zug quer zur Faser ist die schwächste Seite des Holzes. Einen Widerstand ohne
Verstärkung nennt die SIA 265 von 2012 nicht; sie verlangt eine Verstärkung,
und deren Widerstand gibt man ein.
