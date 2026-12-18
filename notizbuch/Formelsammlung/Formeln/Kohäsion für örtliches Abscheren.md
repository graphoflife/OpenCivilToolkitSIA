---
erzeugt: 4d5ac0b137cc
art: formel
tags: [formel]
normstelle: ["Kap. 9.2.7, 12.5", "Kap. 9.2.7"]
---
> [!info] Normstellen
> Kap. 9.2.7, 12.5 · Kap. 9.2.7

*In der Herleitung: «Kohäsion für örtliches Abscheren»*

$$
c^{*} = \tfrac{2}{3} \cdot c'_{k,3}
$$

*In der Herleitung: «Kohäsion für örtliches Abscheren»*

$$
c^{*}_k = \tfrac{2}{3} \cdot c'_k
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $c'_{k,3}$ | Kohäsion der Schicht 3, charakteristisch | kPa | Zwischenwert |
| $c'_k$ | Kohäsion, charakteristisch | kPa | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
c^{*} = \tfrac{2}{3} \cdot c'_{k,3} = \tfrac{2}{3} \cdot 5\,\mathrm{kPa} = 3.3\,\mathrm{kPa}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
c^{*}_k = \tfrac{2}{3} \cdot c'_k = \tfrac{2}{3} \cdot 0\,\mathrm{kPa} = 0\,\mathrm{kPa}
$$

## Gebraucht von

- [[Spitzendruck drainiert]]

## Im Code

- [[opencivil.geotechnik.fundament#_zwei_drittel|_zwei_drittel]]
- [[opencivil.pfahl.aussen#AeussererWiderstand|AeussererWiderstand._fuss_drainiert]]

## Themen

- [[Äusserer Pfahlwiderstand]]
- [[Fundament]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Wie beim Reibungswinkel: schert der Boden am Fuss nur örtlich ab, zählen
zwei Drittel der Kohäsion (Kap. 9.2.7, 12.5). Aus c' = 6 kN/m² werden
4 kN/m².

Im Grundbruch ebenso, mit «Abscheren: örtlich»: dort an $c'_k$, vor dem
Partialfaktor.
