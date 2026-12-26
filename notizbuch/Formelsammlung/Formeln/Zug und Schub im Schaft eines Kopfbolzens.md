---
erzeugt: 3937fac88532
art: formel
tags: [formel]
normstelle: "SN EN 1992-4, 7.2.3, aus zweiter Hand"
---
> [!info] Normstelle
> SN EN 1992-4, 7.2.3, aus zweiter Hand

*In der Herleitung: «Zug und Schub zusammen, quadratisch»*

$$
\eta_{B} = \sqrt{\left(\frac{N_{Ed,1}}{N_{Rd,s}}\right)^{2} + \left(\frac{V_{Ed,1}}{V_{Rd,s}}\right)^{2}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $N_{Ed,1}$ | – | kN | [[Zug je Kopfbolzen einer Reihe]] |
| $N_{Rd,s}$ | – | kN | [[Zugwiderstand eines Kopfbolzens]] |
| $V_{Ed,1}$ | – | kN | [[Schub je Kopfbolzen]] |
| $V_{Rd,s}$ | – | kN | [[Schubwiderstand eines Kopfbolzens, Schaft]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\eta_{B} = \sqrt{\left(\frac{N_{Ed,1}}{N_{Rd,s}}\right)^{2} + \left(\frac{V_{Ed,1}}{V_{Rd,s}}\right)^{2}} = \sqrt{\left(\frac{17.8\,\mathrm{kN}}{110.9\,\mathrm{kN}}\right)^{2} + \left(\frac{20\,\mathrm{kN}}{109.5\,\mathrm{kN}}\right)^{2}} = 0.243
$$

## Im Code

- [[opencivil.verbindungen.nachweise_ankerplatte#Bolzenstahl.an_der_platte|Bolzenstahl.an_der_platte]]

## Themen

- [[Stahl der Kopfbolzen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Im Stahl liegen Zug und Schub quer zueinander und zählen wie die zwei Seiten
eines rechtwinkligen Dreiecks.
