---
erzeugt: 28e05f9600b3
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Länge des Köchers in der Richtung der Querkraft, aussen»*

$$
a_0 = h + 2 \cdot \left(t_m + d_w\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $h$ | Höhe der Stütze, in der Richtung der Querkraft | mm | Vorgabe |
| $t_m$ | Dicke der Mörtelfuge | mm | Vorgabe |
| $d_w$ | Dicke der Wände des Köchers | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
a_0 = h + 2 \cdot \left(t_m + d_w\right) = 400\,\mathrm{mm} + 2 \cdot \left(75\,\mathrm{mm} + 250\,\mathrm{mm}\right) = 1050\,\mathrm{mm}
$$

## Gebraucht von

- [[Neigung der Strebe in einem Köcher]]

## Im Code

- [[opencivil.verbindungen.nachweise_koecher#neigung_schreiben|neigung_schreiben]]

## Themen

- [[Strebe in den Längswänden]]
- [[Senkrechte Stäbe des Köchers]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Stütze, auf beiden Seiten der Verguss und eine Wand, in der Richtung der
Querkraft gemessen.
