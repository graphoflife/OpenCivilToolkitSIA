---
erzeugt: c8ea8f12ad75
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Teil der Normalkraft, der durch den Steg geht»*

$$
\kappa_N = \frac{t_w \cdot h_w}{t_w \cdot h_w + 2 \cdot b \cdot t_f}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $t_w$ | – | mm | Zwischenwert |
| $h_w$ | – | mm | Zwischenwert |
| $b$ | – | mm | Zwischenwert |
| $t_f$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\kappa_N = \frac{t_w \cdot h_w}{t_w \cdot h_w + 2 \cdot b \cdot t_f} = \frac{7.1\,\mathrm{mm} \cdot 278.6\,\mathrm{mm}}{7.1\,\mathrm{mm} \cdot 278.6\,\mathrm{mm} + 2 \cdot 150\,\mathrm{mm} \cdot 10.7\,\mathrm{mm}} = 0.381
$$

## Im Code

- [[opencivil.verbindungen.arten.profilstoss#Traegerstoss.form_schreiben|Traegerstoss.form_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Eine Normalkraft dehnt den ganzen Querschnitt gleich, also trägt jeder Teil nach
seiner Fläche. Die Ausrundungen sind weggelassen.
