---
erzeugt: e4c6857de8a5
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 3.2.2.3, Tabelle 5"
---
> [!info] Normstelle
> SIA 262:2025, 3.2.2.3, Tabelle 5

*In der Herleitung: «Zugfestigkeit des Betonstahls, mindestens»*

$$
f_{ub} = 1.05 \cdot f_{yk}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_{yk}$ | Charakteristische Fliessgrenze | N/mm² | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
f_{ub} = 1.05 \cdot f_{yk} = 1.05 \cdot 500\,\mathrm{N}/\mathrm{mm}^{2} = 525\,\mathrm{N}/\mathrm{mm}^{2}
$$

## Gebraucht von

- [[Zugwiderstand eines Ankers aus Betonstahl]]

## Im Code

- [[opencivil.verbindungen.mittel.anker#gewinde_schreiben|gewinde_schreiben]]

## Themen

- [[Anker auf Zug]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein Gewinde reisst, bevor der Stab daneben fliesst; darum zählt hier die
Zugfestigkeit. Die Norm verlangt je Duktilitätsklasse ein kleinstes Verhältnis zur
Fliessgrenze. Gerechnet wird mit dem der Klasse A, 1.05: für die Klassen B und C
liegt das auf der sicheren Seite.
