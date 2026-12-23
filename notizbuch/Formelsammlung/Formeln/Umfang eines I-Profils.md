---
erzeugt: 1fc9684013a8
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Naht rings um die Stütze»*

$$
U_w = 4 \cdot b + 2 \cdot h - 2 \cdot t_w - \left(8 - 2 \cdot \pi\right) \cdot r
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b$ | – | mm | Zwischenwert |
| $h$ | – | mm | Zwischenwert |
| $t_w$ | – | mm | Zwischenwert |
| $r$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  U_w &= 4 \cdot b + 2 \cdot h - 2 \cdot t_w - \left(8 - 2 \cdot \pi\right) \cdot r \\
  &= 4 \cdot 200\,\mathrm{mm} + 2 \cdot 200\,\mathrm{mm} - 2 \cdot 9\,\mathrm{mm} - \left(8 - 2 \cdot \pi\right) \cdot 18\,\mathrm{mm} \\
  &= 1151\,\mathrm{mm}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.arten.stuetzenfuss#Stuetzenfuss|Stuetzenfuss._naht_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Acht Kanten und vier Ausrundungen: jede Ausrundung ist ein Viertelkreis und
spart gegenüber der Ecke $\left(2 - \pi/2\right) \cdot r$.
