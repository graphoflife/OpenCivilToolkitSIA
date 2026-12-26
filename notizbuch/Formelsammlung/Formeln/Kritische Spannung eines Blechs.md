---
erzeugt: aa278636e1a0
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Kritische Spannung»*

$$
\sigma_{cr} = \frac{\pi^{2} \cdot E_a \cdot \left(t\right)^{2}}{12 \cdot \left(L_K\right)^{2}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $E_a$ | Elastizitätsmodul des Baustahls | N/mm² | Vorgabe |
| $t$ | – | mm | Zwischenwert |
| $L_K$ | – | mm | [[Knicklänge eines Blechs am freien Knoten]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\sigma_{cr} = \frac{\pi^{2} \cdot E_a \cdot \left(t\right)^{2}}{12 \cdot \left(L_K\right)^{2}} = \frac{\pi^{2} \cdot 210000\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left(12\,\mathrm{mm}\right)^{2}}{12 \cdot \left(332.8\,\mathrm{mm}\right)^{2}} = 224.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

## Gebraucht von

- [[Druck und Biegung quer in einem Blech]]

## Im Code

- [[opencivil.verbindungen.nachweise_frei#Freiesknicken._stelle|Freiesknicken._stelle]]

## Themen

- [[Knicken der Bleche]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Eulers Knickspannung für einen Streifen: sein Trägheitsradius ist die Dicke
durch die Wurzel aus zwölf. Sie zählt hier nur, um zu sagen, wie stark der Druck
eine Biegung quer zum Blech vergrössert.
