---
erzeugt: 39e9a127b0c0
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 5.5.3.1"
---
> [!info] Normstelle
> SIA 262:2025, 5.5.3.1

$$
s_{max} = \min\left(1.2 \cdot h;\ 300\ \mathrm{mm}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $h$ | Plattendicke | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
s_{max} = \min\left(1.2 \cdot h;\ 300\ \mathrm{mm}\right) = \min\left(1.2 \cdot 300\,\mathrm{mm};\ 300\ \mathrm{mm}\right) = 300\,\mathrm{mm}
$$

## Im Code

- [[opencivil.nachweis.konstruktive_regeln#KonstruktiveRegeln.pruefe|KonstruktiveRegeln.pruefe]]

## Themen

- [[Konstruktive Regeln]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Liegen die Stäbe der Hauptbewehrung zu weit auseinander, öffnen sich
zwischen ihnen breite Risse, und eine Einzellast verteilt sich schlecht in
die Breite. Darum begrenzt SIA 262, 5.5.3.1, ihre Teilung im Bereich der
grössten Beanspruchung: höchstens das 1.2-Fache der Plattendicke und
höchstens 300 mm. Ab $h = 250$ mm gelten also die 300 mm.

Geprüft wird nur in den x-Lagen, der Hauptbewehrung. Mit Zulage zählt der
[[Grösster Achsabstand einer Lage|grösste Achsabstand der Lage]]. Als
Bereich der grössten Beanspruchung nimmt das Werkzeug den Querschnitt, den
man nachweist; wo er es nicht ist, schaltet man die
[[Konstruktive Regeln|konstruktiven Regeln]] aus. Gelten sie, versucht auch
die Bewehrungssuche keine Teilung über $s_{max}$.
