---
erzeugt: 885b1f65358d
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Von der Mitte der Platte bis zum äusseren Ende des Drucks»*

$$
r_c = \min\left[\frac{h_P}{2};\ \frac{h_B}{2} + c\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $h_P$ | Höhe der Ankerplatte | mm | Vorgabe |
| $h_B$ | Höhe des Blechs, längs der Platte | mm | Vorgabe |
| $c$ | – | mm | [[Wirksamer Überstand eines Blechs]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
r_c = \min\left[\frac{h_P}{2};\ \frac{h_B}{2} + c\right] = \min\left[\frac{260\,\mathrm{mm}}{2};\ \frac{220\,\mathrm{mm}}{2} + 47.5\,\mathrm{mm}\right] = 130\,\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.arten.ankerplatte#Ankerplatte.form_schreiben|Ankerplatte.form_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Druck beginnt höchstens so weit ausserhalb des Blechs, wie die Platte
elastisch trägt, und spätestens an ihrem Rand.
