---
erzeugt: 056153612b3c
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Länge, auf der sie drückt: der Träger verdreht sich und drückt vorn mehr»*

$$
l_{eff} = \frac{2}{3} \cdot l_p
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $l_p$ | Länge der Lagerplatte, längs des Trägers | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
l_{eff} = \frac{2}{3} \cdot l_p = \frac{2}{3} \cdot 150\,\mathrm{mm} = 100\,\mathrm{mm}
$$

## Gebraucht von

- [[Mittragende Breite des Stegs an einem Auflager]]

## Im Code

- [[opencivil.verbindungen.arten.stahlauflager#Stahlauflager|Stahlauflager._flaeche_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der belastete Träger verdreht sich am Auflager, und die Platte drückt an der
Kante zum Feld am stärksten. Als Dreieck reichte der Druck über die ganze Länge;
ein Rechteck mit demselben Schwerpunkt ist zwei Drittel so lang.
