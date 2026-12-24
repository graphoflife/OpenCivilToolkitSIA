---
erzeugt: dd53ec9bf96c
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Ihr Winkel zur Faser des zweiten Holzes»*

$$
\alpha_2 = \min\left(\left|\gamma - \varphi\right|;\ 180^{\circ} - \left|\gamma - \varphi\right|\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\gamma$ | Winkel zwischen Stab und zweitem Holz | ° | Vorgabe |
| $\varphi$ | – | ° | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  \alpha_2 &= \min\left(\left|\gamma - \varphi\right|;\ 180^{\circ} - \left|\gamma - \varphi\right|\right) \\
  &= \min\left(\left|90{}^{\circ} - 0{}^{\circ}\right|;\ 180^{\circ} - \left|90{}^{\circ} - 0{}^{\circ}\right|\right) \\
  &= 90{}^{\circ}
\end{aligned}
$$

## Gebraucht von

- [[Lochleibungsfestigkeit schräg zur Faser]]

## Im Code

- [[opencivil.verbindungen.nachweise_holz#Stabduebeltrag._winkel|Stabduebeltrag._winkel]]

## Themen

- [[Bolzen im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Dieselbe Kraft, vom anderen Holz aus gesehen. $\varphi$ ist ihre Richtung ab dem
Stab, $\gamma$ die der zweiten Faser. Eine Faser hat kein Vorne und Hinten, darum
gilt immer der kleinere der beiden Winkel, höchstens 90°.
