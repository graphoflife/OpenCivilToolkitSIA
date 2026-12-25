---
erzeugt: 409c557d4d3a
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Winkel der Strebe gegen die Waagrechte»*

$$
\theta = \arctan\left[\frac{z}{a}\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $z$ | – | mm | [[Hebelarm der inneren Kräfte eines Stabwerks]] |
| $a$ | – | mm | [[Hebelarm der Last auf einer Konsole]], [[Hebelarm an einem ausgeklinkten Auflager]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\theta = \arctan\left[\frac{z}{a}\right] = \arctan\left[\frac{335.9\,\mathrm{mm}}{196.3\,\mathrm{mm}}\right] = 59.7{}^{\circ}
$$

## Gebraucht von

- [[Dicke der Strebe an der Lagerplatte]]
- [[Druck in der Strebe eines Stabwerks]]

## Im Code

- [[opencivil.verbindungen.nachweise_stabwerk#Strebe.im_stabwerk|Strebe.im_stabwerk]]

## Themen

- [[Schräge Strebe]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Je steiler die Strebe, desto kleiner der Zug oben. Flacher als 45° gilt das
einfache Stabwerk nicht mehr: dann ist die Konsole ein Kragarm und wie ein
Träger auf Biegung und Querkraft zu rechnen.
