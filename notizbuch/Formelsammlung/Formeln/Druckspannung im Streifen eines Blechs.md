---
erzeugt: 22ae3ed98b80
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Druckspannung im Streifen»*

$$
\sigma_{K,Ed} = \frac{F_{Ed}}{b_{eff} \cdot t}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $F_{Ed}$ | – | kN | Zwischenwert |
| $b_{eff}$ | – | mm | Zwischenwert |
| $t$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\sigma_{K,Ed} = \frac{F_{Ed}}{b_{eff} \cdot t} = \frac{20\,\mathrm{kN}}{129.3\,\mathrm{mm} \cdot 15\,\mathrm{mm}} = 10.3\,\mathrm{N}/\mathrm{mm}^{2}
$$

## Gebraucht von

- [[Druck und Biegung quer in einem Blech]]

## Im Code

- [[opencivil.verbindungen.nachweise_frei#Freiesknicken|Freiesknicken._im_streifen]]

## Themen

- [[Knicken der Bleche]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Drückt ein Stab über eine Fuge auf ein breites Blech, knickt nicht das ganze
Blech, sondern der Streifen, auf den sich die Kraft unter 30° ausgebreitet hat.
Diese Breite nannte Whitmore 1952 für Knotenbleche.
