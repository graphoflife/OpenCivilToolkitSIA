---
erzeugt: c8db6895732d
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «So tief reicht der Block, der auf jeder Seite ausreisst»*

$$
t_{ef} = \min\left(0.4 \cdot s;\ 1.16 \cdot \sqrt{\frac{M_{u,k}}{f_{h,k} \cdot d}}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $s$ | – | mm | Zwischenwert |
| $M_{u,k}$ | – | Nmm | [[Fliessmoment eines Stabdübels]] |
| $f_{h,k}$ | – | N/mm² | [[Lochleibungsfestigkeit ohne Vorbohrung]], [[Lochleibungsfestigkeit längs der Faser]] |
| $d$ | Durchmesser der Stifte | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  t_{ef} &= \min\left(0.4 \cdot s;\ 1.16 \cdot \sqrt{\frac{M_{u,k}}{f_{h,k} \cdot d}}\right) \\
  &= \min\left(0.4 \cdot 48\,\mathrm{mm};\ 1.16 \cdot \sqrt{\frac{6617\,\mathrm{Nmm}}{20.6\,\mathrm{N}/\mathrm{mm}^{2} \cdot 4\,\mathrm{mm}}}\right) \\
  &= 10.4\,\mathrm{mm}
\end{aligned}
$$

## Gebraucht von

- [[Ausreissen genagelter Blöcke aus Brettschichtholz, auf Abscheren]]
- [[Ausreissen genagelter Blöcke aus Vollholz, auf Abscheren]]
- [[Ausreissen genagelter Blöcke, auf Zug]]

## Im Code

- [[opencivil.verbindungen.nachweise_nagel#GenageltesHolz._tiefe|GenageltesHolz._tiefe]]

## Themen

- [[Holz im Anschluss]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein Nagel drückt nicht auf seiner ganzen Länge gleich: nahe am Blech am
stärksten, weiter innen dreht er sich oder biegt sich um. Nur so tief, wie er
wirklich drückt, reisst er Holz mit.

Der erste Wert gilt für kurze Nägel, die sich als Ganzes drehen, der zweite für
lange, die sich biegen. Beide gelten für ein dünnes Blech und sind hier nach
Vorgabe eingesetzt.
