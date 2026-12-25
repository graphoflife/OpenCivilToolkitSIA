---
erzeugt: 8670deeb7434
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 6.6.3.3, (89)"
---
> [!info] Normstelle
> SIA 263:2013, 6.6.3.3, (89)

*In der Herleitung: «Schubfeld mit Verstärkung»*

$$
V_{Rd} = V_{S,Rd} + \Delta V_{st,Rd}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $V_{S,Rd}$ | – | kN | [[Schubwiderstand eines Schubfelds]] |
| $\Delta V_{st,Rd}$ | – | kN | [[Beitrag von Stegblechen zum Schubfeld]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
V_{Rd} = V_{S,Rd} + \Delta V_{st,Rd} = 353\,\mathrm{kN} + 203\,\mathrm{kN} = 556.1\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.arten.rahmenknoten#Rahmenknoten|Rahmenknoten._schubfeld_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Widerstände addieren sich: der Steg der Stütze, siehe
[[Schubwiderstand eines Schubfelds]], und die Bleche, siehe
[[Beitrag von Stegblechen zum Schubfeld]]. Gewöhnliche Rippen helfen dem
Schubfeld nicht.
