---
erzeugt: f04d0b29f984
art: formel
tags: [formel]
normstelle: ["SIA 262:2025, 4.3.6.2.4", "SIA 262:2025, 4.3.6.2.4, (57)"]
---
> [!info] Normstellen
> SIA 262:2025, 4.3.6.2.4 · SIA 262:2025, 4.3.6.2.4, (57)

$$
b = \sqrt{\frac{4 \cdot A_u}{\pi}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $A_u$ | Fläche innerhalb des Nachweisschnitts | m² | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
b = \sqrt{\frac{4 \cdot A_u}{\pi}} = \sqrt{\frac{4 \cdot 0.419\,\mathrm{m}^{2}}{\pi}} = 730\,\mathrm{mm}
$$

## Gebraucht von

- [[Beiwert der Momentenübertragung]]
- [[Beiwert k_e]]

## Im Code

- [[opencivil.durchstanzen.herleitung#k_e|k_e]]
- [[opencivil.fundament.durchstanzen#_k_e_schreiben|_k_e_schreiben]]

## Themen

- [[Durchstanzen]]
- [[Durchstanzen der Bodenplatte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Für $k_e$ aus der Exzentrizität ([[Beiwert der Momentenübertragung]]) wird
die Fläche innerhalb des Nachweisschnitts durch einen Kreis derselben Fläche
ersetzt; $b$ ist sein Durchmesser (4.3.6.2.4). Am Plattenrand zählt nur die
Fläche in der Platte. Jeder Schnitt hat sein eigenes $b$: um die Stütze, um
die äussersten Anker und um einen Stahlpilz.
