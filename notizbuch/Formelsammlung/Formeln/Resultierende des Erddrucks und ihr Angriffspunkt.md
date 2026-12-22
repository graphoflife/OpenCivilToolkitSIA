---
erzeugt: e1e2c7744869
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Kraft und Angriffspunkt je Meter Wand»*

$$
E_h = \int_0^H e_h \,\mathrm{d}z, \quad z_h = \frac{1}{E_h} \int_0^H e_h \cdot z \,\mathrm{d}z
$$

## Im Code

- [[opencivil.erddruck.herleitung#_resultierende|_resultierende]]

## Themen

- [[Erddruck]]
- [[Stützmauer]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Verlauf über die Tiefe ist stückweise gerade: er knickt oder springt
nur an den Grenzen der Schichten, am Grundwasserspiegel und am Rand der
Zugzone. Die Fläche unter ihm ist die Kraft je Meter Wand, sein
Schwerpunkt die Tiefe, in der sie angreift; das Werkzeug summiert Trapez
um Trapez, waagrecht und lotrecht je für sich. Die Kräfte stehen je
Ursache: der Boden mit der ständigen Auflast, was die veränderliche
Auflast dazugibt – der Erddruck mit ihr weniger der ohne sie –, und das
Wasser.

Ein Dreieck, von null am Kopf bis $e_h$ am Fuss, gibt
$E_h = \tfrac12 \cdot e_h \cdot H$ in $z_h = \tfrac23 \cdot H$; eine
gleichmässige Auflast drückt als Rechteck, mit dem Angriffspunkt in
halber Höhe. Mit $\gamma = 20$ kN/m³, $K_{ah} = 0.279$ und $H = 4$ m ist
$E_h = \tfrac12 \cdot 0.279 \cdot 20 \cdot 4^2 = 44.7$ kN/m, in 2.67 m
Tiefe.
