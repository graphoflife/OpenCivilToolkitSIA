---
erzeugt: 2afb0fd38250
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Moment in der Platte am Flansch»*

$$
M_{p,Ed} = T_{Ed} \cdot m
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $T_{Ed}$ | – | kN | [[Zug der Anker unter Moment und Druck]], [[Zug der Anker, wenn die ganze Platte abhebt]] |
| $m$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
M_{p,Ed} = T_{Ed} \cdot m = 50.5\,\mathrm{kN} \cdot 50\,\mathrm{mm} = 2.53\,\mathrm{kNm}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_einspannung#Plattenbiegung.fall|Plattenbiegung.fall]]

## Themen

- [[Biegung der Fussplatte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Platte ist am Flansch der Stütze eingespannt, und die Anker ziehen an ihrem
freien Teil. Den Steg, der ebenfalls hält, lässt man weg.
