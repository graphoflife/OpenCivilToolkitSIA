---
erzeugt: d5925d0a0c81
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 5.5.1.3"
---
> [!info] Normstelle
> SIA 262:2025, 5.5.1.3

$$
d_c = d - 2 \cdot \left|e\right|
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $d$ | – | m | [[Dicke einer Schwergewichtsmauer in der Fuge]] |
| $\left\vert e\right\vert $ | – | m | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
d_c = d - 2 \cdot \left|e\right| = 2\,\mathrm{m} - 2 \cdot 0.418\,\mathrm{m} = 1.164\,\mathrm{m}
$$

## Gebraucht von

- [[Druck in der Fuge]]
- [[Widerstand der Fuge gegen Abscheren]]

## Im Code

- [[opencivil.stuetzmauer.unbewehrt#Abscheren.in_der_fuge|Abscheren.in_der_fuge]]

## Themen

- [[Abscheren in der Mauer]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ohne Zugfestigkeit muss der gedrückte Teil der Fuge mitten um die
Resultierende liegen, sonst wäre er nicht im Gleichgewicht mit ihr. Zum
näheren Rand sind es $d/2 - |e|$, also ist der gedrückte Teil doppelt so
breit, $d - 2\,|e|$. Steht die Resultierende in der Mitte, drückt die ganze
Fuge; steht sie am Rand, bleibt nichts.
