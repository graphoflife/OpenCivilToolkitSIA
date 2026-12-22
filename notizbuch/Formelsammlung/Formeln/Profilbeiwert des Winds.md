---
erzeugt: 84d471afeba1
art: formel
tags: [formel]
normstelle: "SIA 261:2020, 6.2.1.2, Gl. (12), Tabelle 4"
---
> [!info] Normstelle
> SIA 261:2020, 6.2.1.2, Gl. (12), Tabelle 4

*In der Herleitung: «Profilbeiwert in der Geländekategorie III»*

$$
c_h = 1.6 \cdot \left[\left(\frac{z}{z_g}\right)^{\alpha_r} + 0.375\right]^2
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $z$ | – | m | Zwischenwert |
| $z_g$ | – | m | Zwischenwert |
| $\alpha_r$ | – | – | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
c_h = 1.6 \cdot \left[\left(\frac{z}{z_g}\right)^{\alpha_r} + 0.375\right]^2 = 1.6 \cdot \left[\left(\frac{10\,\mathrm{m}}{450\,\mathrm{m}}\right)^{0.23} + 0.375\right]^2 = 1.003
$$

## Gebraucht von

- [[Staudruck des Winds]]

## Im Code

- [[opencivil.einwirkungen.windherleitung#_staudruck|_staudruck]]

## Themen

- [[Schnee und Wind]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Am Boden bremst die Reibung den Wind, weiter oben ist er schneller. Wie viel,
hängt davon ab, was rundherum steht. Der Beiwert $c_h$ sagt, wie gross der
Staudruck in der Höhe $z$ gegenüber dem Referenzwert der Karte ist
(SIA 261:2020, 6.2.1.3, Gl. (12)).

| Kategorie | Lage | $z_g$ | $\alpha_r$ | $c_h$ bei 10 m |
| --- | --- | --- | --- | --- |
| II | Seeufer | 300 m | 0.16 | 1.46 |
| IIa | grosse Ebene | 380 m | 0.19 | 1.23 |
| III | Ortschaften, freies Feld | 450 m | 0.23 | 1.00 |
| IV | grosse Stadtgebiete | 526 m | 0.30 | 0.74 |

In den Kategorien II bis III gilt der Wert von 5 m auch darunter, in IV der
von 10 m. Über 30 m gilt auch in der Stadt das Profil der Kategorie III.

Gerechnet wird nur am höchsten Punkt des Gebäudes. Der Wert gilt dann für
die ganze Höhe: auf der sicheren Seite, denn weiter unten bläst es weniger.
