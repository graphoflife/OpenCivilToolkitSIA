---
erzeugt: 7748487248c3
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Druckspannung im Streifen am Anfang des Stabs»*

$$
\sigma_{K,Ed} = \frac{N_{Ed}}{t \cdot b_{eff}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $N_{Ed}$ | – | kN | Zwischenwert |
| $t$ | – | mm | Zwischenwert |
| $b_{eff}$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\sigma_{K,Ed} = \frac{N_{Ed}}{t \cdot b_{eff}} = \frac{150\,\mathrm{kN}}{12\,\mathrm{mm} \cdot 212\,\mathrm{mm}} = 59\,\mathrm{N}/\mathrm{mm}^{2}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_knotenblech#Blechknicken.fall|Blechknicken.fall]]

## Themen

- [[Knicken des Knotenblechs]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Gerechnet wird der Streifen dort, wo der Stab beginnt: bis dorthin hat sich
seine Kraft ausgebreitet, und davor liegt das freie Blech. Es ist derselbe
Streifen wie bei der Spannung im Blech, die
[[Mittragende Breite eines Knotenblechs]].
