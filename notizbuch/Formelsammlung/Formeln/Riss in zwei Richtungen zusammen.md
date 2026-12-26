---
erzeugt: ef7b4006e994
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Beide zusammen, linear»*

$$
\eta = \frac{F_{1,Ed}}{R_{1,Rd}} + \frac{F_{2,Ed}}{R_{2,Rd}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $F_{1,Ed}$ | – | kN | Zwischenwert |
| $R_{1,Rd}$ | – | kN | [[Zug in einem Streifen mit Löchern]] |
| $F_{2,Ed}$ | – | kN | Zwischenwert |
| $R_{2,Rd}$ | – | kN | [[Zug in einem Streifen mit Löchern]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\eta = \frac{F_{1,Ed}}{R_{1,Rd}} + \frac{F_{2,Ed}}{R_{2,Rd}} = \frac{20\,\mathrm{kN}}{273.2\,\mathrm{kN}} + \frac{60\,\mathrm{kN}}{244.2\,\mathrm{kN}} = 0.319
$$

## Im Code

- [[opencivil.verbindungen.nachweise_frei#Freierriss|Freierriss._schreiben]]

## Themen

- [[Riss und Fliessen neben den Fugen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Hat die Kraft einer Fuge zwei Anteile, reisst jeder an einer anderen Kante. Wie
sich beides beeinflusst, sagt keine einfache Formel. Die Ausnützungen gerade
zusammenzuzählen liegt auf der sicheren Seite.
