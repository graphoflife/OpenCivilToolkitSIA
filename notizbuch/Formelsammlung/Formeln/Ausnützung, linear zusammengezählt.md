---
erzeugt: 871b840e05d6
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Beide zusammen, linear»*

$$
\eta_{net} = \frac{N_{Ed}}{N_{Rd}} + \frac{M_{q,Ed}}{M_{q,Rd}}
$$

*In der Herleitung: «Alle zusammen, linear»*

$$
\eta_{net} = \frac{N_{Ed}}{N_{Rd}} + \frac{M_{Ed}}{M_{Rd}} + \frac{M_{q,Ed}}{M_{q,Rd}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $N_{Ed}$ | – | kN | Zwischenwert |
| $N_{Rd}$ | – | kN | [[Normalkraftwiderstand eines Restquerschnitts aus Holz]], [[Zugwiderstand im Rest eines Gurts]] |
| $M_{q,Ed}$ | – | kNm | [[Quermoment in einer Lasche]] |
| $M_{q,Rd}$ | – | kNm | [[Biegewiderstand einer Lasche quer]] |
| $M_{Ed}$ | – | kNm | Zwischenwert |
| $M_{Rd}$ | – | kNm | [[Biegewiderstand eines Restquerschnitts aus Holz]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\eta_{net} = \frac{N_{Ed}}{N_{Rd}} + \frac{M_{q,Ed}}{M_{q,Rd}} = \frac{30\,\mathrm{kN}}{159.4\,\mathrm{kN}} + \frac{1.2\,\mathrm{kNm}}{2.83\,\mathrm{kNm}} = 0.612
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\eta_{net} = \frac{N_{Ed}}{N_{Rd}} + \frac{M_{Ed}}{M_{Rd}} + \frac{M_{q,Ed}}{M_{q,Rd}} = \frac{10\,\mathrm{kN}}{274.9\,\mathrm{kN}} + \frac{0.269\,\mathrm{kNm}}{21.24\,\mathrm{kNm}} + \frac{0.4\,\mathrm{kNm}}{4.28\,\mathrm{kNm}} = 0.143
$$

## Im Code

- [[opencivil.verbindungen.nachweise#summe|summe]]

## Themen

- [[Holz im Anschluss]]
- [[Gurt am Versatz]]
- [[Riss durch die Löcher]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Wirken $V$ und $N$ zugleich, zählen ihre Anteile zusammen. Eine Formel dafür
nennt die Norm für den Riss durch die Löcher nicht; linear liegt auf der
sicheren Seite, nach Vorgabe ([[Annahmen]]).
