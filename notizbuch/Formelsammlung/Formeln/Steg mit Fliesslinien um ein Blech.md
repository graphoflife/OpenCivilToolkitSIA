---
erzeugt: 60ca70cd4882
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Fliesslinien um das Blech, an den Flanschen gelenkig»*

$$
F_{Rd} = 2 \cdot m_{Rd} \cdot \left(\frac{l_1}{a_1} + 2 \cdot n_E \cdot \sqrt{\frac{b_1}{a_1}}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $m_{Rd}$ | – | kN | [[Fliessmoment eines Stegs]] |
| $l_1$ | – | mm | Zwischenwert |
| $a_1$ | – | mm | [[Abstand eines Blechs am Steg zum Flansch]] |
| $n_E$ | – | – | Zwischenwert |
| $b_1$ | – | mm | [[Breite des Stegs zwischen den Flanschen]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  F_{Rd} &= 2 \cdot m_{Rd} \cdot \left(\frac{l_1}{a_1} + 2 \cdot n_E \cdot \sqrt{\frac{b_1}{a_1}}\right) \\
  &= 2 \cdot 7.6\,\mathrm{kN} \cdot \left(\frac{260\,\mathrm{mm}}{98\,\mathrm{mm}} + 2 \cdot 2 \cdot \sqrt{\frac{206\,\mathrm{mm}}{98\,\mathrm{mm}}}\right) \\
  &= 128.4\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_einleitung#Stegbiegung._zug|Stegbiegung._zug]]

## Themen

- [[Biegung des Stegs]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Zieht ein Blech quer am Steg, beult er heraus und faltet sich entlang gerader
Linien: zwei neben dem Blech, vier schräge zu seinen Enden und je eine quer
dahinter. Die Arbeit der Kraft ist gleich der Arbeit in den Falten. Wie weit
hinter dem Blech sich die Falten schliessen, ist so gewählt, dass die kleinste
Kraft herauskommt. An den Flanschen dreht der Steg frei; wäre er eingespannt,
trüge er gut die Hälfte mehr. Endet die Stütze gleich über dem Blech, fehlt dort
ein Ende.
