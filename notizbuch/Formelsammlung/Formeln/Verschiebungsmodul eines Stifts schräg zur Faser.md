---
erzeugt: 7eac493d02c7
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 6.2.1.4, Tabelle 21"
---
> [!info] Normstelle
> SIA 265:2012, 6.2.1.4, Tabelle 21

*In der Herleitung: «Im zweiten Holz liegt die Kraft schräg oder quer»*

$$
K_{ser,1,\gamma} = K_{ser,1} \cdot \left(1 - 0.5 \cdot \frac{\gamma}{90^{\circ}}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $K_{ser,1}$ | – | N/mm | [[Verschiebungsmodul eines Stifts, Holz–Holz]] |
| $\gamma$ | Winkel zwischen Stab und zweitem Holz | ° | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  K_{ser,1,\gamma} &= K_{ser,1} \cdot \left(1 - 0.5 \cdot \frac{\gamma}{90^{\circ}}\right) \\
  &= 3996\,\mathrm{N}/\mathrm{mm} \cdot \left(1 - 0.5 \cdot \frac{90{}^{\circ}}{90^{\circ}}\right) \\
  &= 1998\,\mathrm{N}/\mathrm{mm}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.arten.gekreuzt#Gekreuzt.schraeg_schreiben|Gekreuzt.schraeg_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Quer zur Faser gibt das Holz doppelt so viel nach wie längs. Liegt eines der
beiden Hölzer schräg, wird dazwischen geradlinig gemittelt. $\gamma$ zählt immer
als der spitze Winkel.
