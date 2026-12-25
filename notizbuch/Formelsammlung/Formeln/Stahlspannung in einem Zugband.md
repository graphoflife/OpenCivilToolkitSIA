---
erzeugt: 35ab51b0e6a3
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Stahlspannung im Zugband»*

$$
\sigma_{sd} = \frac{T_{Ed}}{A_s}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $T_{Ed}$ | – | kN | Zwischenwert |
| $A_s$ | – | mm² | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\sigma_{sd} = \frac{T_{Ed}}{A_s} = \frac{196.1\,\mathrm{kN}}{616\,\mathrm{mm}^{2}} = 318\,\mathrm{N}/\mathrm{mm}^{2}
$$

## Gebraucht von

- [[Verankerungslänge nach Näherungsstufe 2]]

## Im Code

- [[opencivil.verbindungen.nachweise_ausklinkung#Laengslaenge.vergleich|Laengslaenge.vergleich]]
- [[opencivil.verbindungen.nachweise_stabwerk#Zugbandlaenge.im_stabwerk|Zugbandlaenge.im_stabwerk]]

## Themen

- [[Verankerung des Zugbands]]
- [[Verankerung der Stäbe unten]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Verankert wird die Kraft, die wirkt, nicht die Fliessgrenze: eine Konsole hat
oft mehr Stahl, als die Last braucht, und vorn wenig Platz.
