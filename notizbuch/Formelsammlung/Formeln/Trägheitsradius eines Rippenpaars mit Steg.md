---
erzeugt: 0b85f6f32e80
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Trägheitsradius quer zum Steg»*

$$
i_{R,o} = \sqrt{\frac{t_R \cdot \left(2 \cdot b_R + t_{w,S}\right)^{3} + \left(s_{R,o} - t_R\right) \cdot \left(t_{w,S}\right)^{3}}{12 \cdot A_{R,o}}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $t_R$ | Dicke der Rippen | mm | Vorgabe |
| $b_R$ | Breite einer Rippe, ab dem Steg der Stütze | mm | Vorgabe |
| $t_{w,S}$ | – | mm | Zwischenwert |
| $s_{R,o}$ | – | mm | Zwischenwert |
| $A_{R,o}$ | – | mm² | [[Fläche eines Rippenpaars mit Steg]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  i_{R,o} &= \sqrt{\frac{t_R \cdot \left(2 \cdot b_R + t_{w,S}\right)^{3} + \left(s_{R,o} - t_R\right) \cdot \left(t_{w,S}\right)^{3}}{12 \cdot A_{R,o}}} \\
  &= \sqrt{\frac{10\,\mathrm{mm} \cdot \left(2 \cdot 90\,\mathrm{mm} + 6.5\,\mathrm{mm}\right)^{3} + \left(78\,\mathrm{mm} - 10\,\mathrm{mm}\right) \cdot \left(6.5\,\mathrm{mm}\right)^{3}}{12 \cdot 2307\,\mathrm{mm}^{2}}} \\
  &= 48.4\,\mathrm{mm}
\end{aligned}
$$

## Gebraucht von

- [[Bezogene Schlankheit eines Rippenpaars]]

## Im Code

- [[opencivil.verbindungen.arten.rahmenknoten#Rahmenknoten._druck_schreiben|Rahmenknoten._druck_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Quer zum Steg stehen die Rippen am weitesten aussen, sie bestimmen den Radius
fast allein. Der Streifen Steg bringt Fläche, aber kaum Steifigkeit.
