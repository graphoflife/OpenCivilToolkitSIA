---
erzeugt: 7a207d0aa1bf
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Hebelarm der Last bis zur Mitte dieses Drucks»*

$$
a = a_c + \frac{a_1}{2} + \left(h - d\right) \cdot \frac{H_{Ed}}{F_{Ed}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $a_c$ | Abstand der Last von der Stütze | mm | Vorgabe |
| $a_1$ | – | mm | [[Breite des unteren Knotens einer Konsole]] |
| $h$ | Höhe der Konsole an der Stütze | mm | Vorgabe |
| $d$ | – | mm | Zwischenwert |
| $H_{Ed}$ | – | kN | Zwischenwert |
| $F_{Ed}$ | – | kN | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  a &= a_c + \frac{a_1}{2} + \left(h - d\right) \cdot \frac{H_{Ed}}{F_{Ed}} \\
  &= 150\,\mathrm{mm} + \frac{75.8\,\mathrm{mm}}{2} + \left(400\,\mathrm{mm} - 358\,\mathrm{mm}\right) \cdot \frac{50\,\mathrm{kN}}{250\,\mathrm{kN}} \\
  &= 196.3\,\mathrm{mm}
\end{aligned}
$$

## Gebraucht von

- [[Höhe des Druckknotens eines Stabwerks]]
- [[Winkel der Strebe eines Stabwerks]]
- [[Zug im Zugband eines Stabwerks]]

## Im Code

- [[opencivil.verbindungen.nachweise_stabwerk#gleichgewicht_schreiben|gleichgewicht_schreiben]]

## Themen

- [[Schräge Strebe]]
- [[Zugband]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Weg der Last zur Mitte des unteren Drucks: vom Anschnitt bis zur
Lagerplatte, dazu die halbe Breite des Knotens. Die Kraft H greift oben an der
Konsole an und nicht auf der Höhe des Zugbands; ihr kleines Moment H · (h − d)
wirkt, als stünde die Last um H/F · (h − d) weiter vorn.
