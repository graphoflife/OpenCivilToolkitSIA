---
erzeugt: 76214957bbe5
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 6.5.2.2"
---
> [!info] Normstelle
> SIA 263:2013, 6.5.2.2

*In der Herleitung: «So viel halten die Laschen quer mindestens, in jeder Richtung»*

$$
V_{Q} = 0.025 \cdot N_{Ed}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $N_{Ed}$ | – | kN | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
V_{Q} = 0.025 \cdot N_{Ed} = 0.025 \cdot 800\,\mathrm{kN} = 20\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_stoss#Kontakt.fall|Kontakt.fall]]

## Themen

- [[Kontakt in der Fuge]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Eine gedrückte Stütze ist nie ganz gerade. Am Stoss will sie darum seitlich weg,
und die Laschen müssen einen kleinen Teil des Drucks quer halten können, in
jeder Richtung. Ist die Querkraft aus der Rechnung grösser, gilt sie.
