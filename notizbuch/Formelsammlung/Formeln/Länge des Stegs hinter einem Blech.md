---
erzeugt: d348ba9d52c3
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 4.6.2.1, (14)"
---
> [!info] Normstelle
> SIA 263:2013, 4.6.2.1, (14)

*In der Herleitung: «Länge, auf der der Steg trägt»*

$$
b_1 = l_1 + 2 \cdot c_1
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $l_1$ | – | mm | Zwischenwert |
| $c_1$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
b_1 = l_1 + 2 \cdot c_1 = 200\,\mathrm{mm} + 2 \cdot 50\,\mathrm{mm} = 300\,\mathrm{mm}
$$

## Gebraucht von

- [[Druck eines Blechs auf den Steg]]
- [[Schub im Steg hinter einem Blech]]
- [[Spannung im Steg hinter einem Blech]]

## Im Code

- [[opencivil.verbindungen.nachweise_einleitung#Blecheinleitung|Blecheinleitung._fliessen]]

## Themen

- [[Steg hinter einem Blech]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Im Flansch breitet sich eine Kraft mit 1:5 aus. Hinter einem langen Blech bringt
das wenig, hinter einem kurzen viel. Die Breite endet, wo die Stütze endet, und
in der Mitte zum nächsten Anschluss: sonst zählte derselbe Steg zweimal.
