---
erzeugt: b958d3904f7e
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 6.6.2.5"
---
> [!info] Normstelle
> SIA 263:2013, 6.6.2.5

*In der Herleitung: «Kraft im stärker belasteten Flansch»*

$$
H_{Ed} = \frac{M_{Ed} - M_{w,Ed}}{z} + \frac{N_{Ed}}{2}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $M_{Ed}$ | – | kNm | Zwischenwert |
| $M_{w,Ed}$ | – | kNm | Zwischenwert |
| $z$ | – | mm | Zwischenwert |
| $N_{Ed}$ | – | kN | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
H_{Ed} = \frac{M_{Ed} - M_{w,Ed}}{z} + \frac{N_{Ed}}{2} = \frac{60\,\mathrm{kNm} - 22\,\mathrm{kNm}}{289.3\,\mathrm{mm}} + \frac{0\,\mathrm{kN}}{2} = 131.3\,\mathrm{kN}
$$

## Gebraucht von

- [[Kraft in einem Rippenpaar]]
- [[Kraft je Länge in gleichen Nähten]]

## Im Code

- [[opencivil.verbindungen.nachweise_knoten#flanschkraft_schreiben|flanschkraft_schreiben]]

## Themen

- [[Kehlnaht am Flansch]]
- [[Nähte der Rippen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Vom Moment geht ein Teil durch den Steg, im gleichen Verhältnis, wie er am
Widerstand beteiligt ist: so ist jeder Teil gleich stark ausgenützt. Was bleibt,
teilen sich die Flansche als Kräftepaar. Eine Normalkraft kommt je zur Hälfte
dazu; gezeigt ist der Flansch, in dem sich beides addiert.
