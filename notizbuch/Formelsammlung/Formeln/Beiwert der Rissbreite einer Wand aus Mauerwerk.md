---
erzeugt: 1629bd73c422
art: formel
tags: [formel]
normstelle: "SIA 266:2015, 4.4.1.3, Figur 3 und 12"
---
> [!info] Normstelle
> SIA 266:2015, 4.4.1.3, Figur 3 und 12

*In der Herleitung: «Beiwert der Rissbreite»*

$$
k_r = \frac{12 \cdot 4.1}{\pi^{2}} \cdot \tan\left(2.4 \cdot \frac{e_z}{t_w}\right) \cdot \left[1 + \tan^{2}\left(2.4 \cdot \frac{e_z}{t_w}\right)\right] \cdot \left(3 \cdot \frac{e_z}{t_w} - 0.5\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $e_z$ | Grösste Ausmitte, Betrag | mm | Zwischenwert |
| $t_w$ | Dicke der Wand | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  k_r &= \frac{12 \cdot 4.1}{\pi^{2}} \cdot \tan\left(2.4 \cdot \frac{e_z}{t_w}\right) \cdot \left[1 + \tan^{2}\left(2.4 \cdot \frac{e_z}{t_w}\right)\right] \cdot \left(3 \cdot \frac{e_z}{t_w} - 0.5\right) \\
  &= \frac{12 \cdot 4.1}{\pi^{2}} \cdot \tan\left(2.4 \cdot \frac{45\,\mathrm{mm}}{150\,\mathrm{mm}}\right) \cdot \left[1 + \tan^{2}\left(2.4 \cdot \frac{45\,\mathrm{mm}}{150\,\mathrm{mm}}\right)\right] \cdot \left(3 \cdot \frac{45\,\mathrm{mm}}{150\,\mathrm{mm}} - 0.5\right) \\
  &= 3.09
\end{aligned}
$$

## Gebraucht von

- [[Rechnerische Rissbreite einer Wand aus Mauerwerk]]

## Im Code

- [[opencivil.mauerwerk.gebrauch#Rissbreite.stelle|Rissbreite.stelle]]

## Themen

- [[Mauerwerk]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Steht die Normalkraft ausserhalb des Kerns, $|e_z| > t_w/6$, klafft die
Lagerfuge auf der anderen Seite. Wie weit, sagt die Dehnung dieses Randes:
die Krümmung des Querschnitts mal seinem Abstand von der Nulllinie.
$k_r$ ist diese Dehnung, bezogen auf die mittlere Stauchung
$N/(E_{xk} \cdot l_w \cdot t_w)$.

- Die Krümmung kommt aus Figur 3, wie beim Knicken: mal der Dicke und
  bezogen auf die mittlere Stauchung ist sie
  $\frac{12}{\pi^2} \cdot 4.1 \cdot \tan(2.4 u) \cdot [1 + \tan^2(2.4 u)]$
  mit $u = e_z/t_w$.
- Wächst die Spannung in der Druckzone linear, ist diese
  $3 \cdot (t_w/2 - e_z)$ lang. Der offene Rand liegt dann um
  $(3u - 0.5) \cdot t_w$ hinter der Nulllinie.

Ohne Verformung, bei $h_w/h_E \to 0$, gibt das die Enden der Kurven in
Figur 12: 6.9 für $u = 0.35$, 3.1 für 0.30, 1.25 für 0.25 und 0.33 für
0.20. Die Kurven steigen mit $h_w/h_E$, weil die Wand unter der Last
ausweicht und $e_z$ wächst. Das rechnet die verformte Wand der
[[Rechnerische Rissbreite einer Wand aus Mauerwerk|Rissbreite]]; mit ihr
trifft das Werkzeug die beiden oberen Bilder der Figur 12 auf etwa 0.01
in $h_w/h_E$.

Über $u = 0.375$ endet Figur 3; dort lässt sich die Rissbreite nicht
rechnen.
