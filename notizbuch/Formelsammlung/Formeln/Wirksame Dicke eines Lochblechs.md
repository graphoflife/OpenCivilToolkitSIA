---
erzeugt: 4d701bb2c228
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Ein Lochblech trägt nur zwischen den Löchern»*

$$
t_{ef} = t \cdot \left(1 - \frac{d_0}{a_L}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $t$ | – | mm | Zwischenwert |
| $d_0$ | – | mm | Zwischenwert |
| $a_L$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
t_{ef} = t \cdot \left(1 - \frac{d_0}{a_L}\right) = 2\,\mathrm{mm} \cdot \left(1 - \frac{5\,\mathrm{mm}}{20\,\mathrm{mm}}\right) = 1.5\,\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.nachweise#Blechspannung._schnitt|Blechspannung._schnitt]]

## Themen

- [[Spannung im Blech]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein Lochblech hat überall Löcher, auch wo kein Nagel steckt. Für Zug, Biegung
und Schub rechnet man es wie ein volles Blech, das um den Anteil der Löcher
dünner ist. Bei 5 mm Loch im Raster von 20 mm fehlt ein Viertel.

Den Riss durch eine Lochreihe prüft ein eigener Nachweis.
