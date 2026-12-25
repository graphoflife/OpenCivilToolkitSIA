---
erzeugt: 648d4fb4adf4
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Beide Blöcke halten hinten auf Zug»*

$$
R_{t,d} = 2 \cdot \eta_w \cdot f_{t,0,d} \cdot b_n \cdot t_{ef}
$$

*In der Herleitung: «Der Block hält hinten auf Zug, zwischen den Reihen»*

$$
R_{t,d} = \eta_w \cdot f_{t,0,d} \cdot b_n \cdot t_{ef}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\eta_w$ | Beiwert der Holzfeuchte | – | Vorgabe |
| $f_{t,0,d}$ | Bemessungswert der Zugfestigkeit in Faserrichtung | N/mm² | Vorgabe |
| $b_n$ | – | mm | [[Breite des Blocks an Nägeln]] |
| $t_{ef}$ | – | mm | [[Tiefe des Blocks an Nägeln]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
R_{t,d} = 2 \cdot \eta_w \cdot f_{t,0,d} \cdot b_n \cdot t_{ef} = 2 \cdot 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 64\,\mathrm{mm} \cdot 10.4\,\mathrm{mm} = 16\,\mathrm{kN}
$$

Mit den Zahlen aus dem Beispielprojekt:

$$
R_{t,d} = \eta_w \cdot f_{t,0,d} \cdot b_n \cdot t_{ef} = 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 80\,\mathrm{mm} \cdot 10.4\,\mathrm{mm} = 10\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_nagel#GenageltesHolz._block|GenageltesHolz._block]]

## Themen

- [[Holz im Anschluss]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Hinten am Block reissen die Fasern auf Zug. Zug und Abscheren zählen nicht
zusammen: das Holz versagt spröde, das eine lange vor dem anderen. Es gilt der
grössere der beiden Widerstände.

Die 2 steht für die Blöcke auf beiden Seiten.
