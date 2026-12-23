---
erzeugt: 09fef7e98555
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Naht in der Richtung von V: beidseits des Stegs»*

$$
l_V = 2 \cdot \left(h - 2 \cdot t_f - 2 \cdot r\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $h$ | – | mm | Zwischenwert |
| $t_f$ | – | mm | Zwischenwert |
| $r$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
l_V = 2 \cdot \left(h - 2 \cdot t_f - 2 \cdot r\right) = 2 \cdot \left(200\,\mathrm{mm} - 2 \cdot 15\,\mathrm{mm} - 2 \cdot 18\,\mathrm{mm}\right) = 268\,\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.arten.stuetzenfuss#Stuetzenfuss|Stuetzenfuss._naht_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Eine Querkraft längs des Stegs geht in die Nähte beidseits des Stegs. Es zählt,
was zwischen den Ausrundungen gerade ist.
