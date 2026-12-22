---
erzeugt: 599615609465
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Flächenträgheitsmoment um y, «HEA 300» (HEA 300, um y, die starke Achse)»*

$$
I_y = \frac{t_w \cdot \left(h - 2 \cdot t_f\right)^{3}}{12} + \frac{b \cdot \left(t_f\right)^{3}}{6} + \frac{b \cdot t_f \cdot \left(h - t_f\right)^{2}}{2} + 4 \cdot \left(0.00755 \cdot \left(r\right)^{4} + 0.2146 \cdot \left(r\right)^{2} \cdot \left(\frac{h}{2} - t_f - 0.2234 \cdot r\right)^{2}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $t_w$ | Stegdicke, HEA 300 | mm | Vorgabe |
| $h$ | Höhe, HEA 300 | mm | Vorgabe |
| $t_f$ | Flanschdicke, HEA 300 | mm | Vorgabe |
| $b$ | Breite, HEA 300 | mm | Vorgabe |
| $r$ | Ausrundung, HEA 300 | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  I_y &= \frac{t_w \cdot \left(h - 2 \cdot t_f\right)^{3}}{12} + \frac{b \cdot \left(t_f\right)^{3}}{6} + \frac{b \cdot t_f \cdot \left(h - t_f\right)^{2}}{2} + 4 \cdot \left(0.00755 \cdot \left(r\right)^{4} + 0.2146 \cdot \left(r\right)^{2} \cdot \left(\frac{h}{2} - t_f - 0.2234 \cdot r\right)^{2}\right) \\
  &= \frac{8.5\,\mathrm{mm} \cdot \left(290\,\mathrm{mm} - 2 \cdot 14\,\mathrm{mm}\right)^{3}}{12} + \frac{300\,\mathrm{mm} \cdot \left(14\,\mathrm{mm}\right)^{3}}{6} + \frac{300\,\mathrm{mm} \cdot 14\,\mathrm{mm} \cdot \left(290\,\mathrm{mm} - 14\,\mathrm{mm}\right)^{2}}{2} + 4 \cdot \left(0.00755 \cdot \left(27\,\mathrm{mm}\right)^{4} + 0.2146 \cdot \left(27\,\mathrm{mm}\right)^{2} \cdot \left(\frac{290\,\mathrm{mm}}{2} - 14\,\mathrm{mm} - 0.2234 \cdot 27\,\mathrm{mm}\right)^{2}\right) \\
  &= 18263.48\,\mathrm{cm}^{4}
\end{aligned}
$$

## Gebraucht von

- [[Biegesteifigkeit]]
- [[Biegesteifigkeit um y]]

## Im Code

- [[opencivil.stahlprofile.formen]]

## Themen

- [[Stabquerschnitte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Um die starke Achse, waagrecht durch die halbe Höhe. Drei Teile: der Steg
mit $t_w\,(h - 2t_f)^3/12$; die beiden Flansche mit ihrem Eigenanteil
$b\,t_f^3/12$ und dem Steineranteil $b\,t_f\,((h - t_f)/2)^2$; die vier
Ausrundungen. Ein Zwickel trägt sein Eigenträgheitsmoment $0.00755\,r^4$
bei und mit seiner Fläche $0.2146\,r^2$ den Steineranteil: sein
Schwerpunkt liegt $0.2234\,r$ von beiden Kanten entfernt, also
$h/2 - t_f - 0.2234\,r$ von der Achse.

Die drei Beiwerte sind gerundet wie in der Tabelle des Benutzers. Genau
wären es $1 - \pi/4$, $(10 - 3\pi)/(12 - 3\pi)$ und
$1/3 - \pi/16 - 1/(3\,(12 - 3\pi))$. Nach Vorgabe, nicht nachgeschlagen.

Im Balkensystem gilt es, wenn das Profil «um y» gebogen wird: der Steg
liegt dann in der Ebene des Rahmens.
