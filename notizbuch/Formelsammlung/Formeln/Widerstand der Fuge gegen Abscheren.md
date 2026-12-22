---
erzeugt: 1d53c652e53c
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Widerstand gegen Abscheren»*

$$
V_{Rd} = \tau_{cd,red} \cdot d_c
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\tau_{cd,red}$ | – | N/mm² | [[Schubfestigkeit einer Betonierfuge]] |
| $d_c$ | – | m | [[Gedrückte Breite der Fuge]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
V_{Rd} = \tau_{cd,red} \cdot d_c = 0.35\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1.164\,\mathrm{m} = 410.8\,\mathrm{kN}/\mathrm{m}
$$

## Im Code

- [[opencivil.stuetzmauer.unbewehrt#Abscheren.in_der_fuge|Abscheren.in_der_fuge]]

## Themen

- [[Abscheren in der Mauer]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Den Schub trägt nur der gedrückte Teil der Fuge. Klafft sie weiter, wird er
schmaler und der Widerstand aus der Haftung kleiner; der aus der Reibung
bleibt gleich, weil derselbe Druck auf weniger Fläche wirkt. Bei
Schwergewichtsmauern ist der Widerstand meist ein Mehrfaches des Schubs.
