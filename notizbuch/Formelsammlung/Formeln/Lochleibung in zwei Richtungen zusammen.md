---
erzeugt: 855f9b7215ab
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Beide Richtungen zusammen, quadratisch»*

$$
\eta = \sqrt{\left(\frac{F_{1,Ed}}{F_{b,Rd,1}}\right)^{2} + \left(\frac{F_{2,Ed}}{F_{b,Rd,2}}\right)^{2}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $F_{1,Ed}$ | – | kN | Zwischenwert |
| $F_{b,Rd,1}$ | – | kN | [[Lochleibungswiderstand]], [[Lochleibungswiderstand bei kleinem Lochabstand]] |
| $F_{2,Ed}$ | – | kN | Zwischenwert |
| $F_{b,Rd,2}$ | – | kN | [[Lochleibungswiderstand bei kleinem Lochabstand]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\eta = \sqrt{\left(\frac{F_{1,Ed}}{F_{b,Rd,1}}\right)^{2} + \left(\frac{F_{2,Ed}}{F_{b,Rd,2}}\right)^{2}} = \sqrt{\left(\frac{6.67\,\mathrm{kN}}{117.3\,\mathrm{kN}}\right)^{2} + \left(\frac{20\,\mathrm{kN}}{95.8\,\mathrm{kN}}\right)^{2}} = 0.216
$$

## Im Code

- [[opencivil.verbindungen.nachweise_frei#Freierlochrand|Freierlochrand._schreiben]]

## Themen

- [[Lochleibung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Drückt die Schraube schräg auf den Rand ihres Lochs, hat jede der zwei
Richtungen ihren eigenen Widerstand, weil Randabstand und Lochabstand
verschieden sind. Beide Anteile werden für sich geprüft und quadratisch
zusammengezählt. Zeigt die Kraft genau in eine Richtung, bleibt der gewöhnliche
Nachweis.
