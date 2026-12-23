---
erzeugt: 771ac1178d86
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Grösste Normalspannung im Blech»*

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_p} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_p\right)^{2}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $N_{Ed}$ | – | kN | Zwischenwert |
| $t$ | – | mm | Zwischenwert |
| $h_p$ | – | mm | Zwischenwert |
| $M_{Ed}$ | – | kNm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_p} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_p\right)^{2}} = \frac{0\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 200\,\mathrm{mm}} + \frac{6 \cdot 5\,\mathrm{kNm}}{10\,\mathrm{mm} \cdot \left(200\,\mathrm{mm}\right)^{2}} = 75\,\mathrm{N}/\mathrm{mm}^{2}
$$

## Gebraucht von

- [[Vergleichsspannung im Blech]]

## Im Code

- [[opencivil.verbindungen.nachweise#Blechspannung._schnitt|Blechspannung._schnitt]]

## Themen

- [[Spannung im Blech]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Das Blech an der Naht ist ein stehendes Rechteck: $N$ gibt eine gleichmässige
Spannung, $M$ eine, die zu den Rändern hin wächst. Gerechnet wird elastisch.
