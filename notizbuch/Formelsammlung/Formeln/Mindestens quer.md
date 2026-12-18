---
erzeugt: bacee2426939
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 5.5.3.2"
---
> [!info] Normstelle
> SIA 262:2025, 5.5.3.2

*In der Herleitung: «Mindestens ein Fünftel der Bewehrung quer dazu»*

$$
a_{s,min} = 0.2 \cdot a_{sy}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $a_{sy}$ | – | mm²/m | [[Bewehrung je Meter]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
a_{s,min} = 0.2 \cdot a_{sy} = 0.2 \cdot 1340\,\mathrm{mm}^{2}/\mathrm{m} = 268\,\mathrm{mm}^{2}/\mathrm{m}
$$

## Im Code

- [[opencivil.fundament.konstruktiv#Querbewehrung.ein_teil|Querbewehrung.ein_teil]]

## Themen

- [[Querbewehrung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Eine Platte trägt nicht nur in ihrer Hauptrichtung: auch quer dazu entstehen
Momente, und die Bewehrung quer verteilt örtliche Lasten und hält Risse
zusammen. Darum muss sie mindestens 20 % der Bewehrung in der anderen Richtung
sein (SIA 262:2025, 5.5.3.2), im Beispiel $0.2 \cdot 1340 = 268$ mm²/m.

Am Einzelfundament tragen beide Richtungen, und das Werkzeug prüft jede gegen
die andere. Am Streifen trägt die Querbewehrung unter der Wand; die
Längsbewehrung muss mindestens ein Fünftel von ihr sein.
