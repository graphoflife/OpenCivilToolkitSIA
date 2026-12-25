---
erzeugt: 6d8e9ffb99f8
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Fläche der Rippen mit diesem Streifen»*

$$
A_{R,o} = 2 \cdot b_R \cdot t_R + s_{R,o} \cdot t_{w,S}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b_R$ | Breite einer Rippe, ab dem Steg der Stütze | mm | Vorgabe |
| $t_R$ | Dicke der Rippen | mm | Vorgabe |
| $s_{R,o}$ | – | mm | Zwischenwert |
| $t_{w,S}$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
A_{R,o} = 2 \cdot b_R \cdot t_R + s_{R,o} \cdot t_{w,S} = 2 \cdot 90\,\mathrm{mm} \cdot 10\,\mathrm{mm} + 78\,\mathrm{mm} \cdot 6.5\,\mathrm{mm} = 2307\,\mathrm{mm}^{2}
$$

## Gebraucht von

- [[Knicken eines Rippenpaars]]
- [[Trägheitsradius eines Rippenpaars mit Steg]]

## Im Code

- [[opencivil.verbindungen.arten.rahmenknoten#Rahmenknoten._druck_schreiben|Rahmenknoten._druck_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein Stück Steg knickt mit den Rippen: im Innern der Stütze 25-mal seine Dicke,
an ihrem Ende 12-mal. Mehr als der Abstand der beiden Rippenpaare zählt nie,
sonst wäre dasselbe Stück zweimal gebraucht.
