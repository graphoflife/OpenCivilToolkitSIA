---
erzeugt: 1a21e23ff99f
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 4.2.6, (27)"
---
> [!info] Normstelle
> SIA 265:2012, 4.2.6, (27)

*In der Herleitung: «Oder an seinen beiden Flanken auf Abscheren, bis zum Hirnholz»*

$$
R_{v,d} = \eta_w \cdot 2 \cdot 0.8 \cdot f_{v,d} \cdot \Sigma t \cdot l
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\eta_w$ | Beiwert der Holzfeuchte | – | Vorgabe |
| $f_{v,d}$ | Bemessungswert der Schubfestigkeit | N/mm² | Vorgabe |
| $\Sigma t$ | – | mm | Zwischenwert |
| $l$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  R_{v,d} &= \eta_w \cdot 2 \cdot 0.8 \cdot f_{v,d} \cdot \Sigma t \cdot l \\
  &= 1 \cdot 2 \cdot 0.8 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 150\,\mathrm{mm} \cdot 340\,\mathrm{mm} \\
  &= 146.9\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_holz#HolzImAnschluss._block|HolzImAnschluss._block]]

## Themen

- [[Holz im Anschluss]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Block mit den Stabdübeln kann auch seitlich abscheren, an beiden Flanken
bis zum Hirnholz. Die Norm gibt dafür eine Formel für Brettschichtholz und
verlangt eine Mindestlänge der Scherfläche. Der Block hält so viel wie der
stärkere der beiden Wege: Stirn und Flanken brechen im Holz spröd und nicht
gleichzeitig, darum zählen sie nicht zusammen.
