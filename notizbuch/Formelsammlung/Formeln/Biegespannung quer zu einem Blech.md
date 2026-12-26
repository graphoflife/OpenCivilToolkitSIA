---
erzeugt: 802d63d64d4c
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Die Kraft greift neben der Ebene des Blechs an und biegt es quer»*

$$
\sigma_{z} = \frac{6 \cdot M_{z,Ed}}{b_K \cdot \left(t\right)^{2}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $M_{z,Ed}$ | – | kNm | Zwischenwert |
| $b_K$ | – | mm | Zwischenwert |
| $t$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\sigma_{z} = \frac{6 \cdot M_{z,Ed}}{b_K \cdot \left(t\right)^{2}} = \frac{6 \cdot 0.393\,\mathrm{kNm}}{400\,\mathrm{mm} \cdot \left(12\,\mathrm{mm}\right)^{2}} = 41\,\mathrm{N}/\mathrm{mm}^{2}
$$

## Gebraucht von

- [[Druck und Biegung quer in einem Blech]]

## Im Code

- [[opencivil.verbindungen.nachweise_frei#Freiesknicken._stelle|Freiesknicken._stelle]]

## Themen

- [[Knicken der Bleche]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Liegt ein Blech neben einem anderen statt in derselben Ebene, greift die Kraft
um die halben Dicken daneben an. Quer zu seiner Fläche ist ein Blech weich, und
schon ein kleiner Versatz gibt eine grosse Biegespannung. Unter Zug richten sich
die Bleche auf und die Biegung verschwindet; unter Druck wächst sie.
