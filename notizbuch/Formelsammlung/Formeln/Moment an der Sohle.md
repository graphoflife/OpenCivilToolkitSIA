---
erzeugt: 824dcf5cedcc
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

$$
M_{x,S} = M_x + V_x \cdot h
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $M_x$ | – | kNm | Zwischenwert |
| $V_x$ | – | kN | Zwischenwert |
| $h$ | Höhe des Fundaments an der Stütze oder Wand | m | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
M_{x,S} = M_x + V_x \cdot h = 420\,\mathrm{kNm} + 60\,\mathrm{kN} \cdot 0.6\,\mathrm{m} = 456\,\mathrm{kNm}
$$

## Gebraucht von

- [[Ausmitte an der Sohle]]
- [[Grösste Pressung bei klaffender Fuge]]
- [[Grösste Pressung im Kern]]
- [[Kleinste Pressung im Kern]]

## Im Code

- [[opencivil.fundament.herleitung#_sohlmoment|_sohlmoment]]

## Themen

- [[Fundament]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Stütze greift oben am Fundament an, die Sohle liegt um die Höhe $h$
tiefer. Eine Querkraft der Stütze wirkt darum an der Sohle mit dem Hebel $h$
und kommt zu ihrem Moment hinzu: $M_{x,S} = M_x + V_x \cdot h$, im Beispiel
$420 + 60 \cdot 0.6 = 456$ kNm. Das gilt je Richtung, mit $M_y$ und $V_y$
ebenso, am Streifen je Meter.

Ein positives $V_x$ wirkt in +x und erhöht die Pressung am Rand +x wie ein
positives $M_x$. Liegt ein Streifen als Vertiefung am Rand einer Bodenplatte,
mit der Platte nur auf einer Seite, steht sein Gewicht nicht mittig: für den
Boden kommt dann noch das Moment des Gewichts dazu. Mit der Normalkraft folgt
daraus die [[Ausmitte an der Sohle]].
