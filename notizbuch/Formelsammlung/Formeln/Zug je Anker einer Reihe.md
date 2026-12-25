---
erzeugt: 562fc0d529af
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Zug je Anker»*

$$
F_{t,Ed} = \frac{T_{Ed}}{n_A}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $T_{Ed}$ | – | kN | [[Zug der Anker unter Moment und Druck]], [[Zug der Anker, wenn die ganze Platte abhebt]] |
| $n_A$ | Anker je Seite der Stütze | – | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
F_{t,Ed} = \frac{T_{Ed}}{n_A} = \frac{50.5\,\mathrm{kN}}{2} = 25.3\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_einspannung#Ankerzug.fall|Ankerzug.fall]]

## Themen

- [[Anker auf Zug]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Anker einer Seite stehen gleich weit vom Flansch: jeder bekommt gleich viel.
Hebelkräfte kommen keine dazu, weil die Platte allein als Kragarm hält.
