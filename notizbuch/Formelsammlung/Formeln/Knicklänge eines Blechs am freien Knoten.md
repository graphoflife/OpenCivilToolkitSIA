---
erzeugt: d0bd2d180587
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Knicklänge: das eine Ende kann quer ausweichen»*

$$
L_K = 1.2 \cdot \ell_{frei}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\ell_{frei}$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
L_K = 1.2 \cdot \ell_{frei} = 1.2 \cdot 277.3\,\mathrm{mm} = 332.8\,\mathrm{mm}
$$

## Gebraucht von

- [[Bezogene Schlankheit eines Blechs]]
- [[Kritische Spannung eines Blechs]]

## Im Code

- [[opencivil.verbindungen.nachweise_frei#Freiesknicken._stelle|Freiesknicken._stelle]]

## Themen

- [[Knicken der Bleche]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Von der Stelle, die es hält, knickt ein Blech wie ein kurzer Stab, so weit der
Druck in ihm reicht. Was dazwischen nur lose an ihm hängt, hält es nicht.
Schliesst in seiner Ebene ein weiteres gedrücktes Blech an, weicht der Stoss mit
aus, und beide knicken zusammen. Hielten beide Enden fest und könnte keines
ausweichen, wäre der Beiwert klein. An einem Knoten aber kann der angeschlossene
Stab das eine Ende quer mitnehmen. Aus Versuchen an Knotenblechen stammt dafür
der Beiwert 1.2.
