---
erzeugt: eec12665fc1c
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Druck unter dem Flansch, im Gleichgewicht mit den Ankern»*

$$
C_{Ed} = T_{Ed} + N_{Ed}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $T_{Ed}$ | – | kN | [[Zug der Anker unter Moment und Druck]] |
| $N_{Ed}$ | – | kN | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
C_{Ed} = T_{Ed} + N_{Ed} = 50.5\,\mathrm{kN} + 300\,\mathrm{kN} = 350.5\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_einspannung#Einspanndruck|Einspanndruck._druck]]

## Themen

- [[Druck unter dem Flansch]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Das Gleichgewicht in lotrechter Richtung: unter dem Flansch drückt, was die
Stütze drückt, und dazu, was die Anker ziehen. $N_{Ed}$ ist hier der Druck der
Stütze, bei Zug also negativ.
