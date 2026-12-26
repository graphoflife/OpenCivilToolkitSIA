---
erzeugt: 08ae3bd21de5
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «V greift neben der Platte an und dreht an ihr»*

$$
M_{Ed} = V_{Ed} \cdot e
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $V_{Ed}$ | – | kN | Zwischenwert |
| $e$ | Abstand der Querkraft von der Platte | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
M_{Ed} = V_{Ed} \cdot e = 80\,\mathrm{kN} \cdot 60\,\mathrm{mm} = 4.8\,\mathrm{kNm}
$$

## Gebraucht von

- [[Höhe des gedrückten Streifens an einer Ankerplatte]]
- [[Platz für den Druck unter einer Ankerplatte ohne Zug]]
- [[Zug der Kopfbolzen, wenn beide Reihen ziehen]]

## Im Code

- [[opencivil.verbindungen.nachweise_ankerplatte#moment_schreiben|moment_schreiben]]

## Themen

- [[Druck unter der Ankerplatte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Querkraft greift vor der Platte an, etwa in den Schrauben am Blech. Mit
diesem Abstand dreht sie an der Platte.
