---
erzeugt: 977f3a959d86
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Grösste Normalspannung an der Kante der Ausklinkung»*

$$
\sigma_{Ed} = \frac{N_{Ed}}{A_A} + \frac{M_{Ed}}{W_A}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $N_{Ed}$ | – | kN | Zwischenwert |
| $A_A$ | – | mm² | [[Fläche an der Ausklinkung]], [[Fläche eines Stegs]] |
| $M_{Ed}$ | – | kNm | [[Moment an der Ausklinkung]] |
| $W_A$ | – | cm³ | [[Widerstandsmoment an der Ausklinkung]], [[Widerstandsmoment eines Stegs]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\sigma_{Ed} = \frac{N_{Ed}}{A_A} + \frac{M_{Ed}}{W_A} = \frac{0\,\mathrm{kN}}{3375\,\mathrm{mm}^{2}} + \frac{6.8\,\mathrm{kNm}}{125.5\,\mathrm{cm}^{3}} = 54.2\,\mathrm{N}/\mathrm{mm}^{2}
$$

## Gebraucht von

- [[Vergleichsspannung im Blech]]

## Im Code

- [[opencivil.verbindungen.nachweise#Ausklinkung.fall|Ausklinkung.fall]]

## Themen

- [[Träger an der Ausklinkung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Elastisch, an der Kante der Ausklinkung. Die Stelle wird mit der mittleren
Schubspannung im Steg zusammen betrachtet, obwohl am freien Rand kein Schub
wirkt: das ist auf der sicheren Seite.
