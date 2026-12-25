---
erzeugt: 45b5c2de1e95
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Was die beiden Rippen davon nehmen»*

$$
F_{R,Ed} = k_R \cdot H_{Ed}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $k_R$ | – | – | Zwischenwert |
| $H_{Ed}$ | – | kN | [[Flanschkraft in einem Rahmenknoten]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
F_{R,Ed} = k_R \cdot H_{Ed} = 0.73 \cdot 270.1\,\mathrm{kN} = 198\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_knoten#Rippennaht.am_knoten|Rippennaht.am_knoten]]

## Themen

- [[Nähte der Rippen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Am Widerstand sind Rippen und Steg beteiligt; die Kraft teilt sich im selben
Verhältnis. Die Rippen geben ihren Teil danach über die Nähte an den Steg
weiter.
