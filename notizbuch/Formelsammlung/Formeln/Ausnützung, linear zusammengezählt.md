---
erzeugt: afca42db1670
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Beide zusammen, linear»*

$$
\eta_{w,net} = \frac{V_{Ed}}{V_{Rd,w,v}} + \frac{N_{Ed}}{R_{Rd,w,N}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $V_{Ed}$ | – | kN | Zwischenwert |
| $V_{Rd,w,v}$ | – | kN | [[Schub im Nettoquerschnitt]] |
| $N_{Ed}$ | – | kN | Zwischenwert |
| $R_{Rd,w,N}$ | – | kN | [[Ausreissen eines Blocks]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\eta_{w,net} = \frac{V_{Ed}}{V_{Rd,w,v}} + \frac{N_{Ed}}{R_{Rd,w,N}} = \frac{80\,\mathrm{kN}}{320\,\mathrm{kN}} + \frac{50\,\mathrm{kN}}{431\,\mathrm{kN}} = 0.366
$$

## Im Code

- [[opencivil.verbindungen.nachweise#summe|summe]]

## Themen

- [[Riss durch die Löcher]]
- [[Holz im Anschluss]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Wirken $V$ und $N$ zugleich, zählen ihre Anteile zusammen. Eine Formel dafür
nennt die Norm für den Riss durch die Löcher nicht; linear liegt auf der
sicheren Seite, nach Vorgabe ([[Annahmen]]).
