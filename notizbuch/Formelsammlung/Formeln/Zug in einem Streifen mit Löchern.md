---
erzeugt: b798e90ec8c9
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 5.1.2.1, (39)"
---
> [!info] Normstelle
> SIA 263:2013, 5.1.2.1, (39)

*In der Herleitung: «Der Streifen ohne seine Löcher»*

$$
R_{1,Rd} = \frac{0.9 \cdot f_u \cdot \left(b_{eff,1} - n_1 \cdot d_0\right) \cdot t}{\gamma_{M2}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_u$ | Zugfestigkeit | N/mm² | Vorgabe |
| $b_{eff,1}$ | – | mm | Zwischenwert |
| $n_1$ | – | – | Zwischenwert |
| $d_0$ | – | mm | Zwischenwert |
| $t$ | – | mm | Zwischenwert |
| $\gamma_{M2}$ | Widerstandsbeiwert für Verbindungsmittel und Nettoquerschnitt | – | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  R_{1,Rd} &= \frac{0.9 \cdot f_u \cdot \left(b_{eff,1} - n_1 \cdot d_0\right) \cdot t}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left(69.3\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 12\,\mathrm{mm}}{1.25} \\
  &= 208.3\,\mathrm{kN}
\end{aligned}
$$

## Gebraucht von

- [[Riss in zwei Richtungen zusammen]]

## Im Code

- [[opencivil.verbindungen.nachweise_frei#Freierriss|Freierriss._schreiben]]

## Themen

- [[Riss und Fliessen neben den Fugen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Kraft der Schrauben breitet sich in der Wand unter 30° nach beiden Seiten
aus. Auf der Höhe der letzten Schraube trägt darum nicht die ganze Wand, sondern
ein Streifen, und in ihm fehlen die Löcher. Dort darf der Stahl örtlich fliessen
und sich verfestigen; massgebend ist der Bruch, mit 0.9 mal der Zugfestigkeit.
