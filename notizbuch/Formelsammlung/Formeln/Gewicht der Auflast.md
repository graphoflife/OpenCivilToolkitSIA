---
erzeugt: 50c68c1b6c4c
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

$$
G_A = \gamma_A \cdot V_A
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\gamma_A$ | Raumlast der Auflast | kN/m³ | Vorgabe |
| $V_A$ | – | m³ | [[Volumen der Auflast]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
G_A = \gamma_A \cdot V_A = 20\,\mathrm{kN}/\mathrm{m}^{3} \cdot 3.336\,\mathrm{m}^{3} = 66.7\,\mathrm{kN}
$$

## Gebraucht von

- [[Gewicht an der Sohle]]

## Im Code

- [[opencivil.fundament.herleitung#gewicht_schreiben|gewicht_schreiben]]

## Themen

- [[Fundament]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Auflast ist, was über dem Fundament liegt, meist Boden, bis zur Höhe $h_A$
über seiner Oberkante an der Stütze. Ihr Gewicht ist ihr Volumen mal ihre
Raumlast, im Beispiel
$20\,\mathrm{kN/m^3} \cdot 3.336\,\mathrm{m^3} = 66.7\,\mathrm{kN}$. Zum
[[Volumen der Auflast]] zählt die Fläche oben ohne die Stütze, beim Anzug
dazu, was über der fallenden Oberseite liegt.

Sie hält das Fundament gegen Kippen und Gleiten und belastet zugleich den
Boden. Darum zählt sie zum [[Gewicht an der Sohle]] und bekommt dort, wie das
Fundament, je nach Nachweis einen ungünstigen oder günstigen Beiwert.
