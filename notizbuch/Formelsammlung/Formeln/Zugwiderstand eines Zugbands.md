---
erzeugt: 17c14659193d
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Was die Stäbe halten»*

$$
T_{Rd} = A_s \cdot f_{yd}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $A_s$ | – | mm² | [[Stahlquerschnitt eines Zugbands]] |
| $f_{yd}$ | Bemessungswert der Fliessgrenze | N/mm² | [[Bemessungswert der Fliessgrenze]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
T_{Rd} = A_s \cdot f_{yd} = 616\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 267.7\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_ausklinkung#Laengszug.vergleich|Laengszug.vergleich]]
- [[opencivil.verbindungen.nachweise_stabwerk#Zugbandzug.im_stabwerk|Zugbandzug.im_stabwerk]]

## Themen

- [[Zugband]]
- [[Stäbe unten im Träger]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Das Zugband darf fliessen, bevor der Beton bricht: das kündigt sich mit Rissen
an.
