---
erzeugt: 9ea52f7abca1
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 5.1.2.1, (38)"
---
> [!info] Normstelle
> SIA 263:2013, 5.1.2.1, (38)

*In der Herleitung: «Der volle Streifen»*

$$
R_{1,Rd} = b_{eff,1} \cdot t \cdot f_{yd}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b_{eff,1}$ | – | mm | Zwischenwert |
| $t$ | – | mm | Zwischenwert |
| $f_{yd}$ | Bemessungswert der Streckgrenze | N/mm² | [[Bemessungswert der Streckgrenze]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
R_{1,Rd} = b_{eff,1} \cdot t \cdot f_{yd,\text{S355}} = 80\,\mathrm{mm} \cdot 10\,\mathrm{mm} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 270.5\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_frei#Freierriss|Freierriss._schreiben]]

## Themen

- [[Riss und Fliessen neben den Fugen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Derselbe Streifen ohne Löcher, oder unter Druck, wo die Schrauben ihre Löcher
füllen: er trägt mit der Streckgrenze. Der Winkel von 30° ist eine alte Regel
der Praxis und stammt aus Versuchen an Knotenblechen.
