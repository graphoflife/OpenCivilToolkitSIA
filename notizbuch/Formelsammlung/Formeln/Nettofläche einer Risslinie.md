---
erzeugt: cd24564f7de3
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Steg des Trägers: Schub durch die Lochreihe»*

$$
A_{v,w,v} = \left(l_{v,w,v} - n_{v,w,v} \cdot d_0\right) \cdot t_w
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $l_{v,w,v}$ | – | mm | Zwischenwert |
| $n_{v,w,v}$ | – | – | Zwischenwert |
| $d_0$ | – | mm | Zwischenwert |
| $t_w$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  A_{v,w,v} &= \left(l_{v,w,v} - n_{v,w,v} \cdot d_0\right) \cdot t_w \\
  &= \left(278.6\,\mathrm{mm} - 3 \cdot 22\,\mathrm{mm}\right) \cdot 7.1\,\mathrm{mm} \\
  &= 1509\,\mathrm{mm}^{2}
\end{aligned}
$$

## Gebraucht von

- [[Ausreissen eines Blocks]]
- [[Schub im Nettoquerschnitt]]

## Im Code

- [[opencivil.verbindungen.nachweise#Lochriss.riss|Lochriss.riss]]

## Themen

- [[Riss durch die Löcher]]
- [[Steg von beiden Seiten]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Was vom Blech übrig bleibt, wenn man ihm entlang der Linie die Löcher abzieht.
Endet die Linie in einem Loch, zählt es halb.
