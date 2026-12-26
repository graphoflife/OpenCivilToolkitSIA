---
erzeugt: bc0333ec94d4
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Der grösste Druck an seinem Rand, als stünde das ganze Blech unter ihm»*

$$
\sigma_{K,Ed} = \frac{6 \cdot M_{y,Ed}}{t \cdot \left(b\right)^{2}} - \frac{N_{Ed}}{b \cdot t}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $M_{y,Ed}$ | – | kNm | Zwischenwert |
| $t$ | – | mm | Zwischenwert |
| $b$ | – | mm | Zwischenwert |
| $N_{Ed}$ | – | kN | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\sigma_{K,Ed} = \frac{6 \cdot M_{y,Ed}}{t \cdot \left(b\right)^{2}} - \frac{N_{Ed}}{b \cdot t} = \frac{6 \cdot 14.767\,\mathrm{kNm}}{12\,\mathrm{mm} \cdot \left(400\,\mathrm{mm}\right)^{2}} - \frac{81.9\,\mathrm{kN}}{400\,\mathrm{mm} \cdot 12\,\mathrm{mm}} = 29.1\,\mathrm{N}/\mathrm{mm}^{2}
$$

## Gebraucht von

- [[Druck und Biegung quer in einem Blech]]

## Im Code

- [[opencivil.verbindungen.nachweise_frei#Freiesknicken|Freiesknicken._voll]]

## Themen

- [[Knicken der Bleche]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein Blech, das in seiner Ebene gebogen und gedrückt wird, ist an einem Rand am
stärksten gedrückt. Der Nachweis nimmt an, das ganze Blech stünde unter diesem
grössten Druck: so wird aus der ungleichen Spannung ein einfacher Druckstab, und
das Ergebnis liegt auf der sicheren Seite.
