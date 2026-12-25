---
erzeugt: 34687b3f4705
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 4.6.2.1, Figur 10"
---
> [!info] Normstelle
> SIA 263:2013, 4.6.2.1, Figur 10

*In der Herleitung: «Breite, auf der der Steg der Stütze mitträgt»*

$$
b_{w} = t_{f,T} + 10 \cdot t_{f,S}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $t_{f,T}$ | – | mm | Zwischenwert |
| $t_{f,S}$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
b_{w} = t_{f,T} + 10 \cdot t_{f,S} = 10.7\,\mathrm{mm} + 10 \cdot 10\,\mathrm{mm} = 110.7\,\mathrm{mm}
$$

## Gebraucht von

- [[Krafteinleitung ohne Rippen]]

## Im Code

- [[opencivil.verbindungen.arten.rahmenknoten#Rahmenknoten._stelle_schreiben|Rahmenknoten._stelle_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Im Flansch breitet sich die Kraft aus: auf jede Flanschdicke Tiefe fünf Dicken
zur Seite. Ein dicker Flansch hilft dem Steg also mehr als ein dicker Steg sich
selbst.
