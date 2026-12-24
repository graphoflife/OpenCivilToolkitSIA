---
erzeugt: da5dd098629a
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Zug, den die Strebe in den Gurt bringt»*

$$
N_{x,Ed} = F_{Ed} \cdot \cos \beta
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $F_{Ed}$ | – | kN | Zwischenwert |
| $\beta$ | Winkel zwischen Strebe und Gurt | ° | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
N_{x,Ed} = F_{Ed} \cdot \cos \beta = 45\,\mathrm{kN} \cdot \cos 45{}^{\circ} = 31.8\,\mathrm{kN}
$$

## Gebraucht von

- [[Moment im Rest eines Gurts]]

## Im Code

- [[opencivil.verbindungen.nachweise_versatz#Versatzgurt._rest|Versatzgurt._rest]]

## Themen

- [[Gurt am Versatz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Was die Strebe waagrecht schiebt, muss der Gurt als Zug zurückhalten. Den
lotrechten Teil nimmt das Auflager darunter.
