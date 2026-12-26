---
erzeugt: 74d644f5b7cb
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Breite des Streifens, der drückt»*

$$
b_c = \min\left[b_P;\ t_B + 2 \cdot c\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b_P$ | Breite der Ankerplatte | mm | Vorgabe |
| $t_B$ | Dicke des Blechs | mm | Vorgabe |
| $c$ | – | mm | [[Wirksamer Überstand eines Blechs]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
b_c = \min\left[b_P;\ t_B + 2 \cdot c\right] = \min\left[200\,\mathrm{mm};\ 12\,\mathrm{mm} + 2 \cdot 47.5\,\mathrm{mm}\right] = 107\,\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.arten.ankerplatte#Ankerplatte.form_schreiben|Ankerplatte.form_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Neben dem Blech biegt sich die Platte vom Beton weg. Bis zum Abstand c drückt
sie noch mit der vollen Festigkeit; weiter aussen zählt sie nicht.
