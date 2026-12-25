---
erzeugt: afffbb1a4aa8
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 5.1.2.1, (38)"
---
> [!info] Normstelle
> SIA 263:2013, 5.1.2.1, (38)

*In der Herleitung: «Der volle Flansch fliesst»*

$$
N_{f,Rd} = \frac{b \cdot t_f \cdot f_y}{\gamma_{M1}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b$ | – | mm | Zwischenwert |
| $t_f$ | – | mm | Zwischenwert |
| $f_y$ | Streckgrenze | N/mm² | Vorgabe |
| $\gamma_{M1}$ | Widerstandsbeiwert für Festigkeits- und Stabilitätsnachweise | – | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
N_{f,Rd} = \frac{b \cdot t_f \cdot f_y}{\gamma_{M1}} = \frac{150\,\mathrm{mm} \cdot 10.7\,\mathrm{mm} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} = 542.6\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_stoss#Flanschzug.fall|Flanschzug.fall]]

## Themen

- [[Zug im Flansch am Stoss]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein Flansch unter Zug fliesst, bevor er reisst, solange er keine Löcher hat. Mit
Löchern gilt daneben [[Zug im Nettoquerschnitt]], und der kleinere der beiden
zählt.
