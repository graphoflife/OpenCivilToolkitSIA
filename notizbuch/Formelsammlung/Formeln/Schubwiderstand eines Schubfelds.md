---
erzeugt: aec145a24af9
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 6.6.3.3, (89)"
---
> [!info] Normstelle
> SIA 263:2013, 6.6.3.3, (89)

*In der Herleitung: «Was der Steg der Stütze im Schubfeld trägt»*

$$
V_{S,Rd} = \frac{\tau_S \cdot A_v}{\gamma_{M1}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\tau_S$ | – | N/mm² | Zwischenwert |
| $A_v$ | – | mm² | Zwischenwert |
| $\gamma_{M1}$ | Widerstandsbeiwert für Festigkeits- und Stabilitätsnachweise | – | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
V_{S,Rd} = \frac{\tau_S \cdot A_v}{\gamma_{M1}} = \frac{205\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1808\,\mathrm{mm}^{2}}{1.05} = 353\,\mathrm{kN}
$$

## Gebraucht von

- [[Schubfeld mit Stegblechen]]

## Im Code

- [[opencivil.verbindungen.arten.rahmenknoten#Rahmenknoten|Rahmenknoten._schubfeld_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Steg der Stütze zwischen den Rippen oder Flanschen wirkt wie der Steg eines
kurzen Trägers. Die Schubfläche ist die eines gewalzten Profils; ist der Steg
schlank, zählt sein Schubbeulen, siehe
[[Schubwiderstand des Stegs eines I-Profils]].
