---
erzeugt: bc9b995a1af2
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Schubspannung im Blech, gleichmässig verteilt»*

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_p}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $V_{Ed}$ | – | kN | Zwischenwert |
| $t$ | – | mm | Zwischenwert |
| $h_p$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_p} = \frac{100\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 200\,\mathrm{mm}} = 50\,\mathrm{N}/\mathrm{mm}^{2}
$$

## Gebraucht von

- [[Vergleichsspannung im Blech]]

## Im Code

- [[opencivil.verbindungen.nachweise#Ausklinkung.fall|Ausklinkung.fall]]
- [[opencivil.verbindungen.nachweise#Blechspannung._schnitt|Blechspannung._schnitt]]

## Themen

- [[Spannung im Blech]]
- [[Träger an der Ausklinkung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

$V$ verteilt sich gleichmässig über die Höhe des Blechs. Elastisch wäre die
Spannung in der Mitte anderthalbmal so gross, an den Rändern null; gleichmässig
ist sie, sobald das Blech fliesst ([[Annahmen]]).
