---
erzeugt: 8611768baa67
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Querschnittsfläche, «HEA 300» (HEA 300, um y, die starke Achse)»*

$$
A = 2 \cdot b \cdot t_f + \left(h - 2 \cdot t_f\right) \cdot t_w + 4 \cdot 0.2146 \cdot \left(r\right)^{2}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b$ | Breite, HEA 300 | mm | Vorgabe |
| $t_f$ | Flanschdicke, HEA 300 | mm | Vorgabe |
| $h$ | Höhe, HEA 300 | mm | Vorgabe |
| $t_w$ | Stegdicke, HEA 300 | mm | Vorgabe |
| $r$ | Ausrundung, HEA 300 | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  A &= 2 \cdot b \cdot t_f + \left(h - 2 \cdot t_f\right) \cdot t_w + 4 \cdot 0.2146 \cdot \left(r\right)^{2} \\
  &= 2 \cdot 300\,\mathrm{mm} \cdot 14\,\mathrm{mm} + \left(290\,\mathrm{mm} - 2 \cdot 14\,\mathrm{mm}\right) \cdot 8.5\,\mathrm{mm} + 4 \cdot 0.2146 \cdot \left(27\,\mathrm{mm}\right)^{2} \\
  &= 112.53\,\mathrm{cm}^{2}
\end{aligned}
$$

## Gebraucht von

- [[Dehnsteifigkeit]]
- [[Eigengewicht eines Stabs]]

## Im Code

- [[opencivil.stahlprofile.formen]]

## Themen

- [[Stabquerschnitte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Zwei Flansche $b \times t_f$, dazwischen der Steg $(h - 2t_f) \times t_w$,
und in den vier Ecken zwischen Steg und Flansch je eine Ausrundung mit
Radius $r$. Was eine Ausrundung an Fläche bringt, ist ein Zwickel: das
Quadrat $r \times r$ ohne den Viertelkreis,
$(1 - \pi/4)\,r^2 \approx 0.2146\,r^2$.

Die Formel ist die der Tabelle des Benutzers, mit demselben gerundeten
Beiwert – nach Vorgabe, nicht nachgeschlagen. Sie gilt für IPE, HEA, HEB
und HEM. Mit der Dichte des Materials gibt die Fläche das Eigengewicht des
Stabs.
