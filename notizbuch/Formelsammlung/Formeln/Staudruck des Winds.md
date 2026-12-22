---
erzeugt: 2813d7e9e98f
art: formel
tags: [formel]
normstelle: "SIA 261:2020, 6.2.1.1, Gl. (11)"
---
> [!info] Normstelle
> SIA 261:2020, 6.2.1.1, Gl. (11)

*In der Herleitung: «Staudruck am höchsten Punkt»*

$$
q_p = c_h \cdot q_{p0}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $c_h$ | Profilbeiwert | – | [[Profilbeiwert des Winds]] |
| $q_{p0}$ | Referenzwert des Staudrucks | kN/m² | Zwischenwert, Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
q_p = c_h \cdot q_{p0} = 1.003 \cdot 0.9\,\mathrm{kN}/\mathrm{m}^{2} = 0.9\,\mathrm{kN}/\mathrm{m}^{2}
$$

## Gebraucht von

- [[Winddruck auf eine Fläche]]
- [[Windkraft auf das Gebäude]]

## Im Code

- [[opencivil.einwirkungen.windherleitung#_staudruck|_staudruck]]

## Themen

- [[Schnee und Wind]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Staudruck ist der Druck, den die bewegte Luft auf eine Fläche ausübt, die
sie ganz aufhält (SIA 261:2020, 6.2.1.1, Gl. (11)). $q_{p0}$ steht in der
Karte des Anhangs E: 0.9, 1.1 oder 1.3 kN/m², auf Kämmen und in den
Übergangszonen mehr. Böen sind darin enthalten.

$c_h$ rechnet ihn auf die Höhe und die Umgebung um
([[Profilbeiwert des Winds]]). Bei 10 m Höhe und $q_{p0} = 0.9$ sind es
0.90 kN/m² in einer Ortschaft und 1.31 am Seeufer.
