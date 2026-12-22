---
erzeugt: be1c78aff663
art: formel
tags: [formel]
normstelle: "SIA 261:2020, 6.2.3.2, Gl. (15)"
---
> [!info] Normstelle
> SIA 261:2020, 6.2.3.2, Gl. (15)

*In der Herleitung: «Windkraft quer zum First, Wind 0°, von links»*

$$
Q_{k,1} = c_{red,1} \cdot c_d \cdot c_{f1} \cdot q_p \cdot A_{ref,1}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $c_{red,1}$ | Reduktionsfaktor | – | Zwischenwert |
| $c_d$ | Dynamischer Faktor | – | Vorgabe |
| $c_{f1}$ | Kraftbeiwert | – | Zwischenwert |
| $q_p$ | Staudruck am höchsten Punkt | kN/m² | [[Staudruck des Winds]] |
| $A_{ref,1}$ | Bezugsfläche b · h | m² | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  Q_{k,1} &= c_{red,1} \cdot c_d \cdot c_{f1} \cdot q_p \cdot A_{ref,1} \\
  &= 0.81 \cdot 1 \cdot 0.89 \cdot 0.9\,\mathrm{kN}/\mathrm{m}^{2} \cdot 300\,\mathrm{m}^{2} \\
  &= 194.9\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.einwirkungen.windherleitung#_kraefte|_kraefte]]

## Themen

- [[Schnee und Wind]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Für die Aussteifung und das Fundament zählt nicht jede Fläche, sondern was
das ganze Gebäude abbekommt (SIA 261:2020, 6.2.3.2, Gl. (15)). Der Anhang C
gibt dafür drei Kraftbeiwerte: quer zum First, längs und lotrecht. Der
Innendruck kommt nicht vor, er hebt sich auf.

- $c_{red}$ (Figur 9): eine Böe trifft eine grosse Wand nie überall
  gleichzeitig mit voller Stärke. Je grösser die Wand, desto kleiner der
  Beiwert. Auf das Dach gilt 1.0.
- $c_d$ (6.3.5): bei einem hohen, schlanken Gebäude schaukelt der Wind die
  Schwingung auf. Meist ist er 1.0.
- $A_{ref}$: quer $b \cdot h$, längs die Fläche des Giebels, lotrecht
  $b \cdot d$.

Eine negative lotrechte Kraft hebt das Dach ab. Quer und längs greift die
Kraft mindestens 5 % der Gebäudelänge neben der Mitte an und verdreht das
Gebäude (6.2.3.4).
