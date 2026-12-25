---
erzeugt: 7ddb9fa4ad8d
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 4.2.6, (26)"
---
> [!info] Normstelle
> SIA 265:2012, 4.2.6, (26)

*In der Herleitung: «Oder auf Abscheren, am Boden und an beiden Flanken»*

$$
R_{v,d} = 2 \cdot \eta_w \cdot 0.6 \cdot f_{v,d} \cdot l_n \cdot \left(b_n + 2 \cdot t_{ef}\right)
$$

*In der Herleitung: «Oder auf Abscheren, am Boden und an beiden Flanken»*

$$
R_{v,d} = \eta_w \cdot 0.6 \cdot f_{v,d} \cdot l_n \cdot \left(b_n + 2 \cdot t_{ef}\right)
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

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  R_{v,d} &= 2 \cdot \eta_w \cdot 0.6 \cdot f_{v,d,\text{D30}} \cdot l_n \cdot \left(b_n + 2 \cdot t_{ef}\right) \\
  &= 2 \cdot 1 \cdot 0.6 \cdot 2\,\mathrm{N}/\mathrm{mm}^{2} \cdot 166\,\mathrm{mm} \cdot \left(64\,\mathrm{mm} + 2 \cdot 8.8\,\mathrm{mm}\right) \\
  &= 32.5\,\mathrm{kN}
\end{aligned}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  R_{v,d} &= \eta_w \cdot 0.6 \cdot f_{v,d,\text{D30}} \cdot l_n \cdot \left(b_n + 2 \cdot t_{ef}\right) \\
  &= 0.8 \cdot 0.6 \cdot 2\,\mathrm{N}/\mathrm{mm}^{2} \cdot 170.8\,\mathrm{mm} \cdot \left(78\,\mathrm{mm} + 2 \cdot 9.5\,\mathrm{mm}\right) \\
  &= 15.9\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_nagel#GenageltesHolz._block|GenageltesHolz._block]]

## Themen

- [[Holz im Anschluss]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Block hängt am Boden und an seinen beiden Flanken. Der Beiwert 0.6 zieht ab,
dass sich der Schub ungleich verteilt und Vollholz beim Trocknen reisst.

Mehr Abstand zum Hirnholz hilft hier am meisten.
