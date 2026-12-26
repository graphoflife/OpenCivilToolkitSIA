---
erzeugt: 998b1980e01e
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Was quer am Steg zieht, das Moment als gleich grosse Kraft auf der ganzen Länge»*

$$
F_{Ed} = H_{1,Ed} + \frac{6 \cdot \left(M_{1,Ed}\right)}{l_1}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $H_{1,Ed}$ | – | kN | Zwischenwert |
| $M_{1,Ed}$ | – | kNm | Zwischenwert |
| $l_1$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
F_{Ed} = H_{1,Ed} + \frac{6 \cdot \left(M_{1,Ed}\right)}{l_1} = 42.4\,\mathrm{kN} + \frac{6 \cdot \left(0\,\mathrm{kNm}\right)}{260\,\mathrm{mm}} = 42.4\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_einleitung#Stegbiegung._zug|Stegbiegung._zug]]

## Themen

- [[Biegung des Stegs]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Das Moment in der Ebene des Blechs zieht an einem Ende mehr. Es zählt als
gleichmässige Kraft von der Grösse am Rand. Sitzen mehrere Bleche nah
beieinander und ziehen nach derselben Seite, biegen sie den Steg zusammen.
