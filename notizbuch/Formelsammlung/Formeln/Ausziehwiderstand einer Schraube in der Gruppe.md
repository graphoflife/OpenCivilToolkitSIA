---
erzeugt: e6a106694e63
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 6.5.3.5, (103)"
---
> [!info] Normstelle
> SIA 265:2012, 6.5.3.5, (103)

*In der Herleitung: «Was das Gewinde einer Schraube hält, auf Ausziehen und Eindrücken»*

$$
R_{ax,1,d} = \eta_w \cdot \left(n_{tot}\right)^{-0.1} \cdot \pi \cdot d \cdot l_1 \cdot f_{v,\alpha,d}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\eta_w$ | Beiwert der Holzfeuchte | – | Vorgabe |
| $n_{tot}$ | – | – | Zwischenwert |
| $d$ | Nenndurchmesser der Schrauben | mm | Vorgabe |
| $l_1$ | Gewinde im Nebenträger, längs der Schraube | mm | Vorgabe |
| $f_{v,\alpha,d}$ | – | N/mm² | [[Scherfestigkeit am Gewinde einer Holzschraube]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  R_{ax,1,d} &= \eta_w \cdot \left(n_{tot}\right)^{-0.1} \cdot \pi \cdot d \cdot l_1 \cdot f_{v,\alpha,d} \\
  &= 1 \cdot \left(4\right)^{-0.1} \cdot \pi \cdot 8\,\mathrm{mm} \cdot 120\,\mathrm{mm} \cdot 2.37\,\mathrm{N}/\mathrm{mm}^{2} \\
  &= 6.21\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_vollgewinde#Gewindetrag|Gewindetrag._widerstand]]

## Themen

- [[Gewinde im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Mantel des Gewindes mal seine Festigkeit, mit den Beiwerten für Feuchte und
Dauer der Einwirkung. Mehrere Schrauben bekommen nie ganz gleich viel:
$n^{-0.1}$ zieht das ab, bei vier Schrauben 13 %.

Gerechnet wird in beiden Hölzern; das schwächere zählt. Auf Druck gilt derselbe
Wert.
