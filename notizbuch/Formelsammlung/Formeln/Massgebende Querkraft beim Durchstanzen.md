---
erzeugt: b8173134f752
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.3.6.2.6"
---
> [!info] Normstelle
> SIA 262:2025, 4.3.6.2.6

*In der Herleitung: «Massgebende Querkraft»*

$$
V_{d,red} = V_d - \Delta V_d
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $V_d$ | – | kN | Zwischenwert |
| $\Delta V_d$ | – | kN | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
V_{d,red} = V_d - \Delta V_d = 800\,\mathrm{kN} - 109.5\,\mathrm{kN} = 690.5\,\mathrm{kN}
$$

## Im Code

- [[opencivil.fundament.durchstanzen#Durchstanzen|Durchstanzen._schreiben]]

## Themen

- [[Durchstanzen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Nicht die ganze Last der Stütze muss durch den Nachweisschnitt: was der Boden
innerhalb des Schnitts gegen die Sohle drückt, geht auf kurzem Weg von der
Stütze in den Boden und darf abgezogen werden (SIA 262:2025, 4.3.6.2.6). Das
Werkzeug integriert dazu die Pressung aus den Lasten der Stütze über die
Fläche im Schnitt, auch wo sie trapez- oder dreieckförmig ist; im Beispiel
$800 - 109.5 = 690.5$ kN.

Anders als in einer Decke ist dieser Abzug im Fundament gross: je grösser
$d_v$ im Verhältnis zur Sohle, desto mehr Pressung liegt innerhalb des
Schnitts. Gewicht und Auflast zählen nicht mit; sie heben sich mit ihrer
eigenen Pressung auf.
