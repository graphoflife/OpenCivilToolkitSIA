---
erzeugt: 801483602b08
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Trägheitsmoment»*

$$
I_A = \frac{t_w \cdot \left(h_w\right)^{3} + b \cdot \left(t_f\right)^{3}}{12} + t_w \cdot h_w \cdot \left(z_s - \frac{h_w}{2}\right)^{2} + b \cdot t_f \cdot \left(h_w + \frac{t_f}{2} - z_s\right)^{2}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $t_w$ | – | mm | Zwischenwert |
| $h_w$ | – | mm | Zwischenwert |
| $b$ | – | mm | Zwischenwert |
| $t_f$ | – | mm | Zwischenwert |
| $z_s$ | – | mm | [[Schwerpunkt an der Ausklinkung]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  I_A &= \frac{t_w \cdot \left(h_w\right)^{3} + b \cdot \left(t_f\right)^{3}}{12} + t_w \cdot h_w \cdot \left(z_s - \frac{h_w}{2}\right)^{2} + b \cdot t_f \cdot \left(h_w + \frac{t_f}{2} - z_s\right)^{2} \\
  &= \frac{7.1\,\mathrm{mm} \cdot \left(249.3\,\mathrm{mm}\right)^{3} + 150\,\mathrm{mm} \cdot \left(10.7\,\mathrm{mm}\right)^{3}}{12} + 7.1\,\mathrm{mm} \cdot 249.3\,\mathrm{mm} \cdot \left(186.5\,\mathrm{mm} - \frac{249.3\,\mathrm{mm}}{2}\right)^{2} + 150\,\mathrm{mm} \cdot 10.7\,\mathrm{mm} \cdot \left(249.3\,\mathrm{mm} + \frac{10.7\,\mathrm{mm}}{2} - 186.5\,\mathrm{mm}\right)^{2} \\
  &= 2341\,\mathrm{cm}^{4}
\end{aligned}
$$

## Gebraucht von

- [[Widerstandsmoment an der Ausklinkung]]

## Im Code

- [[opencivil.verbindungen.nachweise#Ausklinkung.fall|Ausklinkung.fall]]

## Themen

- [[Träger an der Ausklinkung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Steg und Flansch haben je ihr eigenes Trägheitsmoment und dazu den Anteil aus
dem Abstand ihres Schwerpunkts zum gemeinsamen, den Steinerschen Anteil.
