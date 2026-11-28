---
erzeugt: 162278d22139
art: formel
tags: [formel]
normstelle: "SIA 266:2015, 5.1.3.1"
---
> [!info] Normstelle
> SIA 266:2015, 5.1.3.1

*In der Herleitung: «Die Wand trägt ausser ihrem Eigengewicht Lasten»*

$$
t_{min} = \max\left[t_0;\ \frac{h_w}{28}\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $t_0$ | Kleinste Dicke einer tragenden Wand | mm | Zwischenwert |
| $h_w$ | Höhe der Wand | m | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
t_{min} = \max\left[t_0;\ \frac{h_w}{28}\right] = \max\left[115\,\mathrm{mm};\ \frac{2.7\,\mathrm{m}}{28}\right] = 115\,\mathrm{mm}
$$

## Im Code

- [[opencivil.mauerwerk.konstruktion#Mindestdicke.stelle|Mindestdicke.stelle]]

## Themen

- [[Mauerwerk]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Eine tragende Wand muss sich mauern lassen und darf nicht zu schlank sein:
mindestens 115 mm dick und mindestens ein 28stel der Stockwerkshöhe
(5.1.3.1). Eine Wand, die Schub in ihrer Ebene abträgt, braucht
mindestens 150 mm.

Tragend ist im Werkzeug eine Wand, die ausser ihrem Eigengewicht eine Last
trägt, lotrecht oder waagrecht in ihrer Ebene; eine Schubwand eine, die
eine Last in ihrer Ebene schiebt. Als Stockwerkshöhe gilt die Höhe der
gezeichneten Wand $h_w$. Alle drei Festlegungen sind nicht nachgeschlagen.
