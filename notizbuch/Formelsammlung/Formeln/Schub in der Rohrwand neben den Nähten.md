---
erzeugt: 14ea52b66289
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 5.1.4.1"
---
> [!info] Normstelle
> SIA 263:2013, 5.1.4.1

*In der Herleitung: «Schub in der Wand des Rohrs neben den vier Nähten»*

$$
V_{Rd,R} = 4 \cdot l_S \cdot t_R \cdot \frac{\tau_y}{\gamma_{M1}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $l_S$ | Länge jeder der vier Nähte am Rohr | mm | Vorgabe |
| $t_R$ | – | mm | Zwischenwert |
| $\tau_y$ | Fliessschubspannung | N/mm² | Vorgabe |
| $\gamma_{M1}$ | Widerstandsbeiwert für Festigkeits- und Stabilitätsnachweise | – | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
V_{Rd,R} = 4 \cdot l_S \cdot t_R \cdot \frac{\tau_y}{\gamma_{M1}} = 4 \cdot 160\,\mathrm{mm} \cdot 5\,\mathrm{mm} \cdot \frac{205\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} = 624.8\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_rohr#RohrAmSchlitz|RohrAmSchlitz._neben_den_naehten]]

## Themen

- [[Rohr am Schlitz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Neben jeder Naht muss die Wand des Rohrs dieselbe Kraft weitergeben wie die
Naht. Bei einer dünnen Wand reisst sie dort eher als die Naht.
