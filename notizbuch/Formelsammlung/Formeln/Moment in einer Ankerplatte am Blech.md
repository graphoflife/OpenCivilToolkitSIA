---
erzeugt: ed0475c48a07
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Moment in der Platte am Blech, aus den Bolzen einer Seite»*

$$
M_{p,Ed} = N_{Ed,1} \cdot \Sigma m
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $N_{Ed,1}$ | – | kN | [[Zug je Kopfbolzen einer Reihe]] |
| $\Sigma m$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
M_{p,Ed} = N_{Ed,1} \cdot \Sigma m = 17.8\,\mathrm{kN} \cdot 54\,\mathrm{mm} = 0.96\,\mathrm{kNm}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_ankerplatte#Ankerplattenbiegung.an_der_platte|Ankerplattenbiegung.an_der_platte]]

## Themen

- [[Biegung der Ankerplatte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Neben dem Blech ist die Platte ein Kragarm, an dessen Ende die Bolzen ziehen.
Bei mehreren Bolzen auf einer Seite zählt jeder mit seinem eigenen Abstand vom
Blech.
