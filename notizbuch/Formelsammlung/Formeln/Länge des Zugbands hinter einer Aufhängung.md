---
erzeugt: 097e9052a156
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Was hinter der Aufhängung bleibt»*

$$
l_T = l_S - 2 \cdot e_h
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $l_S$ | Länge der Stäbe im Träger, ab der Ausklinkung | mm | Vorgabe |
| $e_h$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
l_T = l_S - 2 \cdot e_h = 650\,\mathrm{mm} - 2 \cdot 115\,\mathrm{mm} = 420\,\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_ausklinkung#Nasenlaenge.innen|Nasenlaenge.innen]]

## Themen

- [[Verankerung des Zugbands]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Bis zur Aufhängung zieht im Zugband noch die ganze Kraft. Erst dahinter darf es
sie an den Beton abgeben: von seiner Länge im Träger zählt nur, was hinter 2 ·
e_h liegt.
