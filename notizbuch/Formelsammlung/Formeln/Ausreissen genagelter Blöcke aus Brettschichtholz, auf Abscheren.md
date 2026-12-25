---
erzeugt: 2b052973e15f
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 4.2.6, (27)"
---
> [!info] Normstelle
> SIA 265:2012, 4.2.6, (27)

*In der Herleitung: «Oder auf Abscheren, am Boden und an beiden Flanken»*

$$
R_{v,d} = 2 \cdot \eta_w \cdot 0.8 \cdot f_{v,d} \cdot l_n \cdot \left(b_n + 2 \cdot t_{ef}\right)
$$

*In der Herleitung: «Oder auf Abscheren, am Boden und an beiden Flanken»*

$$
R_{v,d} = \eta_w \cdot 0.8 \cdot f_{v,d} \cdot l_n \cdot \left(b_n + 2 \cdot t_{ef}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\eta_w$ | Beiwert der Holzfeuchte | – | Vorgabe |
| $f_{v,d}$ | Bemessungswert der Schubfestigkeit | N/mm² | Vorgabe |
| $l_n$ | – | mm | [[Länge des Blocks an Nägeln]] |
| $b_n$ | – | mm | [[Breite des Blocks an Nägeln]] |
| $t_{ef}$ | – | mm | [[Tiefe des Blocks an Nägeln]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  R_{v,d} &= 2 \cdot \eta_w \cdot 0.8 \cdot f_{v,d} \cdot l_n \cdot \left(b_n + 2 \cdot t_{ef}\right) \\
  &= 2 \cdot 1 \cdot 0.8 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 166\,\mathrm{mm} \cdot \left(64\,\mathrm{mm} + 2 \cdot 10.4\,\mathrm{mm}\right) \\
  &= 40.5\,\mathrm{kN}
\end{aligned}
$$

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  R_{v,d} &= \eta_w \cdot 0.8 \cdot f_{v,d} \cdot l_n \cdot \left(b_n + 2 \cdot t_{ef}\right) \\
  &= 1 \cdot 0.8 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 166\,\mathrm{mm} \cdot \left(80\,\mathrm{mm} + 2 \cdot 10.4\,\mathrm{mm}\right) \\
  &= 24.1\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_nagel#GenageltesHolz._block|GenageltesHolz._block]]

## Themen

- [[Holz im Anschluss]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Block hängt am Boden und an seinen beiden Flanken. Der Beiwert 0.8 zieht ab,
dass sich der Schub entlang der Faser ungleich verteilt; Brettschichtholz hat
weniger Risse als Vollholz und darf mehr.

Mehr Abstand zum Hirnholz hilft hier am meisten.
