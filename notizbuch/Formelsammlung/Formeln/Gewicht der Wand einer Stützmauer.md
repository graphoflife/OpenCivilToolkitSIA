---
erzeugt: 6b75fa1dba19
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Gewicht der Wand»*

$$
G_W = \gamma_c \cdot \frac{d_o + d_u}{2} \cdot \left(H - h_F\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\gamma_c$ | – | kN/m³ | [[Raumlast des Stahlbetons einer Stützmauer]] |
| $d_o$ | Dicke der Wand oben | m | Vorgabe |
| $d_u$ | Dicke der Wand unten, an der Fussplatte | m | Vorgabe |
| $H$ | Höhe der Mauer von der Sohle bis zur Oberkante | m | Vorgabe |
| $h_F$ | Dicke der Fussplatte | m | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  G_W &= \gamma_c \cdot \frac{d_o + d_u}{2} \cdot \left(H - h_F\right) \\
  &= 25\,\mathrm{kN}/\mathrm{m}^{3} \cdot \frac{0.3\,\mathrm{m} + 0.3\,\mathrm{m}}{2} \cdot \left(4\,\mathrm{m} - 0.4\,\mathrm{m}\right) \\
  &= 27\,\mathrm{kN}/\mathrm{m}
\end{aligned}
$$

## Im Code

- [[opencivil.stuetzmauer.herleitung#_gewicht_winkel|_gewicht_winkel]]

## Themen

- [[Stützmauer]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Wand steht auf der Fussplatte und ist darum $H - h_F$ hoch. Wird sie nach
oben dünner, ist ihr Querschnitt ein Trapez: es zählt die mittlere Dicke. Die
Rückseite bleibt lotrecht, die Vorderseite neigt sich; der Schwerpunkt rückt
damit nach hinten. Im Beispiel wiegt die Wand 27 kN/m – der Boden auf der
Fussplatte wiegt fast sechsmal so viel.
