---
erzeugt: 78fbd0a1c51f
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Schwerpunkt, ab der Kante der Ausklinkung»*

$$
z_s = \frac{t_w \cdot \left(h_w\right)^{2} / 2 + b \cdot t_f \cdot \left(h_w + t_f / 2\right)}{A_A}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $t_w$ | – | mm | Zwischenwert |
| $h_w$ | – | mm | Zwischenwert |
| $b$ | – | mm | Zwischenwert |
| $t_f$ | – | mm | Zwischenwert |
| $A_A$ | – | mm² | [[Fläche an der Ausklinkung]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  z_s &= \frac{t_w \cdot \left(h_w\right)^{2} / 2 + b \cdot t_f \cdot \left(h_w + t_f / 2\right)}{A_A} \\
  &= \frac{7.1\,\mathrm{mm} \cdot \left(249.3\,\mathrm{mm}\right)^{2} / 2 + 150\,\mathrm{mm} \cdot 10.7\,\mathrm{mm} \cdot \left(249.3\,\mathrm{mm} + 10.7\,\mathrm{mm} / 2\right)}{3375\,\mathrm{mm}^{2}} \\
  &= 186.5\,\mathrm{mm}
\end{aligned}
$$

## Gebraucht von

- [[Trägheitsmoment an der Ausklinkung]]
- [[Widerstandsmoment an der Ausklinkung]]

## Im Code

- [[opencivil.verbindungen.nachweise#Ausklinkung.fall|Ausklinkung.fall]]

## Themen

- [[Träger an der Ausklinkung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Gemessen ab der Kante der Ausklinkung. Der Flansch unten ist schwer und zieht
den Schwerpunkt zu sich: zur Kante oben ist es weiter als zur Unterkante,
und dort ist darum die Spannung am grössten.
