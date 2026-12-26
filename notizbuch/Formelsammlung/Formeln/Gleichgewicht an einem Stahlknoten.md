---
erzeugt: 3401babb7a33
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 6.6.3.1"
---
> [!info] Normstelle
> SIA 263:2013, 6.6.3.1

*In der Herleitung: «Gleichgewicht von oben nach unten: F\_i lotrecht nach oben, H\_i waagrecht nach rechts, s\_i ab der Achse der Stütze»*

$$
N_u = N_o + \sum F_i \qquad V_u = V_o + \sum H_i \qquad M_u = M_o + \sum \left(s_i \cdot F_i + C_i\right) - V \cdot \Delta z
$$

## Im Code

- [[opencivil.verbindungen.nachweise_stahlknoten#verlauf_schreiben|verlauf_schreiben]]

## Themen

- [[Stütze am Knoten]]
- [[Schub in der Stütze]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Was von oben kommt und was die Anschlüsse bringen, muss unten weitergehen. Man
läuft die Stütze von oben nach unten ab: an jedem Anschluss springen $N$ und
$V$, dazwischen ändert sich nur das Moment, mit $V$ mal dem Weg.
