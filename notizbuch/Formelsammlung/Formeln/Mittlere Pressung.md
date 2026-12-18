---
erzeugt: 75edb003d101
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Mittlere Pressung, für die Setzung»*

$$
\sigma_m = \frac{N_S}{B_x \cdot B_y}
$$

*In der Herleitung: «Mittlere Pressung, für die Setzung»*

$$
\sigma_m = \frac{N_S}{B}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $N_S$ | – | kN | [[Normalkraft an der Sohle]] |
| $B_x$ | Länge der Sohle in x | m | Vorgabe |
| $B_y$ | Länge der Sohle in y | m | Vorgabe |
| $B$ | Breite der Sohle | m | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\sigma_m = \frac{N_S}{B_x \cdot B_y} = \frac{1052.5\,\mathrm{kN}}{2.6\,\mathrm{m} \cdot 2.2\,\mathrm{m}} = 184\,\mathrm{kN}/\mathrm{m}^{2}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\sigma_m = \frac{N_S}{B} = \frac{176.3\,\mathrm{kN}/\mathrm{m}}{1.2\,\mathrm{m}} = 146.9\,\mathrm{kN}/\mathrm{m}^{2}
$$

## Im Code

- [[opencivil.fundament.herleitung|_fall_schreiben]]

## Themen

- [[Fundament]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Last an der Sohle, gleichmässig über ihre Fläche verteilt – ohne den
Einfluss der Momente. Das Werkzeug rechnet sie für jede Kombination des
Gebrauchs, mit dem Gewicht von Fundament und Auflast ohne Beiwert: im Beispiel
$1052.5/5.72 = 184$ kN/m², am Streifen $176.3/1.2 = 146.9$ kN/m².

Sie ist die Last der [[Setzung]]: die Setzung, die das Fundament bindet, teilt
sie in die Wiederbelastung bis zur wirksamen Spannung, die der Boden in der
Tiefe der Sohle vor dem Aushub trug, und die Erstbelastung darüber. Wie
ungleich die Pressung wegen der Momente ist, sagen die
[[Grösste Pressung im Kern|grösste]] und
[[Kleinste Pressung im Kern|kleinste Pressung]].
