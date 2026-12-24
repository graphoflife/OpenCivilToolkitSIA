---
erzeugt: 025d5a8d6731
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 6.9.1.2, (113)"
---
> [!info] Normstelle
> SIA 265:2012, 6.9.1.2, (113)

*In der Herleitung: «Druckfestigkeit schräg zur Faser, Holz auf Holz»*

$$
f_{c,\alpha,d} = \frac{0.8 \cdot f_{c,0,d} \cdot f_{c,90,d}}{0.8 \cdot f_{c,0,d} \cdot \sin^{2} \alpha + f_{c,90,d} \cdot \cos^{2} \alpha}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_{c,0,d}$ | Bemessungswert der Druckfestigkeit in Faserrichtung | N/mm² | Vorgabe |
| $f_{c,90,d}$ | Bemessungswert der Druckfestigkeit quer zur Faser | N/mm² | Vorgabe |
| $\alpha$ | – | ° | [[Winkel an der Stirn eines einfachen Versatzes]], [[Winkel an der Stirn eines doppelten Versatzes]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  f_{c,\alpha,d} &= \frac{0.8 \cdot f_{c,0,d} \cdot f_{c,90,d}}{0.8 \cdot f_{c,0,d} \cdot \sin^{2} \alpha + f_{c,90,d} \cdot \cos^{2} \alpha} \\
  &= \frac{0.8 \cdot 14.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1.9\,\mathrm{N}/\mathrm{mm}^{2}}{0.8 \cdot 14.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot \sin^{2} 22.5{}^{\circ} + 1.9\,\mathrm{N}/\mathrm{mm}^{2} \cdot \cos^{2} 22.5{}^{\circ}} \\
  &= 6.64\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

## Gebraucht von

- [[Widerstand der Stirn eines Versatzes]]
- [[Widerstand unter der Strebe eines Versatzes]]

## Im Code

- [[opencivil.verbindungen.nachweise_versatz#Versatzdruck|Versatzdruck._schief]]

## Themen

- [[Druck am Versatz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Zwischen längs und quer zur Faser fällt die Festigkeit rasch ab. Schon bei 45°
liegt sie nahe beim Wert quer zur Faser, weil dort das weiche Verhalten bestimmt.
Längs zählen nur 80 %, weil sich zwei Stirnen ineinander drücken.
