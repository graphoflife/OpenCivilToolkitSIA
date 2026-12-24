---
erzeugt: 43639a36554f
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Dicke des Seitenholzes»*

$$
t_1 = \frac{b - m \cdot s}{2 \cdot m}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b$ | Breite des Holzes | mm | Vorgabe |
| $m$ | – | – | Zwischenwert |
| $s$ | Breite eines Schlitzes | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
t_1 = \frac{b - m \cdot s}{2 \cdot m} = \frac{160\,\mathrm{mm} - 1 \cdot 10\,\mathrm{mm}}{2 \cdot 1} = 75\,\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.arten.schlitzblech#Schlitzblech.lagen_schreiben|Schlitzblech.lagen_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Regel macht das Mittelholz doppelt so dick wie das Seitenholz. So bekommt
jedes Blech gleich viel Holz, und jeder Stabdübel drückt an jeder Fuge auf
gleich viel Holz.
