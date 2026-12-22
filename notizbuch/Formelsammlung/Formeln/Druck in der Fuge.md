---
erzeugt: f5b4fba3d217
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Druck in der Fuge, hier positiv»*

$$
\sigma_d = \frac{N_{Ed}}{d_c}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $N_{Ed}$ | – | kN/m | Zwischenwert |
| $d_c$ | – | m | [[Gedrückte Breite der Fuge]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\sigma_d = \frac{N_{Ed}}{d_c} = \frac{111.1\,\mathrm{kN}/\mathrm{m}}{1.164\,\mathrm{m}} = 0.1\,\mathrm{N}/\mathrm{mm}^{2}
$$

## Gebraucht von

- [[Schubfestigkeit einer Betonierfuge]]

## Im Code

- [[opencivil.stuetzmauer.unbewehrt#Abscheren.in_der_fuge|Abscheren.in_der_fuge]]

## Themen

- [[Abscheren in der Mauer]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Unbewehrter Beton zieht nicht. Die Normalkraft verteilt sich darum nur auf
den gedrückten Teil der Fuge, [[Gedrückte Breite der Fuge]], und dort
gleichmässig. Die Norm zählt Druck negativ; hier steht er positiv, weil er
der Fuge hilft: er vergrössert die [[Schubfestigkeit einer Betonierfuge]].
