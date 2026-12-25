---
erzeugt: 1d47d75a51b5
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Von der Achse der Stütze zu den Ankern»*

$$
z_t = \frac{h_p}{2} - e_A
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $h_p$ | Länge der Fussplatte, in der Richtung des Stegs | mm | Vorgabe |
| $e_A$ | Abstand der Anker vom Rand der Platte, in der Richtung des Stegs | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
z_t = \frac{h_p}{2} - e_A = \frac{400\,\mathrm{mm}}{2} - 50\,\mathrm{mm} = 150\,\mathrm{mm}
$$

## Gebraucht von

- [[Auskragung einer Fussplatte bis zu den Ankern]]

## Im Code

- [[opencivil.verbindungen.arten.einspannung#Eingespannt._flaeche_schreiben|Eingespannt._flaeche_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Je weiter aussen die Anker stehen, desto weniger ziehen sie – aber desto weiter
kragt die Platte aus.
