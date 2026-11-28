---
erzeugt: 8841c67dbe29
art: formel
tags: [formel]
normstelle: "SIA 266:2015, 4.6.2.2"
---
> [!info] Normstelle
> SIA 266:2015, 4.6.2.2

*In der Herleitung: «Ausnutzungsgrad im Brand»*

$$
\eta_{fi} = \frac{E_d}{R_d}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $E_d$ | Normalkraft im Brand am Fuss des Pfeilers | kN | Zwischenwert |
| $R_d$ | Normalkraftwiderstand des Pfeilers | kN | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\eta_{fi} = \frac{E_d}{R_d} = \frac{65.6\,\mathrm{kN}}{321.3\,\mathrm{kN}} = 0.2
$$

## Im Code

- [[opencivil.mauerwerk.brand#Feuerwiderstandsnachweis.ausnutzung|Feuerwiderstandsnachweis.ausnutzung]]

## Themen

- [[Mauerwerk]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Tabelle 10 nennt die Mindestdicken tragender Wände für einen
Ausnutzungsgrad unter 0.6 (4.6.2.2). Ist die Wand stärker ausgenutzt,
erwärmt sie sich bis zum Versagen weniger weit, und sie muss dicker sein:
so dick wie in der nächsthöheren Klasse oder 25 mm mehr – das Kleinere
genügt, in der höchsten Klasse nur die 25 mm.

Die Norm sagt nicht, mit welchen Lasten $E_d$ zu rechnen ist. Das Werkzeug
nimmt die Normalkraft am Fuss des Pfeilers aus einer Kombination des
Gebrauchs: quasi-ständig, dieselben Lasten wie in der aussergewöhnlichen
Bemessungssituation nach SIA 260:2013, Gl. (17), ohne den Brand selbst.
$R_d$ ist der Widerstand bei Normaltemperatur, nach Gl. (11) oder (17),
mit den Ausmitten dieser Kombination – gerechnet wie im
[[Normalkraftwiderstand eines Pfeilers aus Mauerwerk|Nachweis der Normalkraft]].
Lässt sich $R_d$ nicht bestimmen, nimmt das Werkzeug an, der Grad liege
über 0.6.
