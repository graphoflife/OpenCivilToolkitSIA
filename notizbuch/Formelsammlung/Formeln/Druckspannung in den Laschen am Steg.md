---
erzeugt: 4dd3b45a2157
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Grösste Druckspannung in den beiden Laschen»*

$$
\sigma_{S,Ed} = \frac{N_{w,Ed}}{n_S \cdot t_{S} \cdot h_{S}} + \frac{6 \cdot M_{w,Ed}}{n_S \cdot t_{S} \cdot \left(h_{S}\right)^{2}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $N_{w,Ed}$ | – | kN | Zwischenwert |
| $n_S$ | – | – | Zwischenwert |
| $t_{S}$ | – | mm | Zwischenwert |
| $h_{S}$ | – | mm | Zwischenwert |
| $M_{w,Ed}$ | – | kNm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  \sigma_{S,Ed} &= \frac{N_{w,Ed}}{n_S \cdot t_{S} \cdot h_{S}} + \frac{6 \cdot M_{w,Ed}}{n_S \cdot t_{S} \cdot \left(h_{S}\right)^{2}} \\
  &= \frac{0\,\mathrm{kN}}{2 \cdot 8\,\mathrm{mm} \cdot 220\,\mathrm{mm}} + \frac{6 \cdot 11.2\,\mathrm{kNm}}{2 \cdot 8\,\mathrm{mm} \cdot \left(220\,\mathrm{mm}\right)^{2}} \\
  &= 86.8\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_stoss#Laschendruck._am_steg|Laschendruck._am_steg]]

## Themen

- [[Druck in den Laschen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Laschen am Steg sind zwei stehende Rechtecke. Aus ihrem Teil des Moments
kommt eine Spannung, die von der Mitte zum Rand wächst, aus der Normalkraft eine
gleichmässige. Zug wirkt hier günstig und ist weggelassen.
