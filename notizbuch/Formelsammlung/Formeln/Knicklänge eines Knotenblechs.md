---
erzeugt: 32bb695b5fa8
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Knicklänge: das Ende des Stabs kann quer ausweichen»*

$$
L_K = 1.2 \cdot l_{frei}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $l_{frei}$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
L_K = 1.2 \cdot l_{frei} = 1.2 \cdot 140\,\mathrm{mm} = 168\,\mathrm{mm}
$$

## Gebraucht von

- [[Bezogene Schlankheit eines Blechs]]

## Im Code

- [[opencivil.verbindungen.nachweise_knotenblech#Blechknicken.fall|Blechknicken.fall]]

## Themen

- [[Knicken des Knotenblechs]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Das freie Blech ist kurz, aber sein Ende hängt am Stab, und der kann quer
ausweichen: dann ist die Knicklänge länger als das freie Stück. 1.2 ist
vorsichtig. Im Vergleich mit Versuchen (Dowswell, 2006) trägt ein Blech an einem
Rand damit im Mittel das 2.4-Fache des Gerechneten. Ein kürzeres freies Stück
oder ein dickeres Blech hilft am meisten.
