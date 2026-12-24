---
erzeugt: d1f5aae9bd5c
art: formel
tags: [formel]
normstelle: "SIA 265:2012, Anhang C, (137)"
---
> [!info] Normstelle
> SIA 265:2012, Anhang C, (137)

*In der Herleitung: «Was die wirksame Fläche trägt, quer zur Faser gedrückt»*

$$
R_{c,90,d} = \eta_w \cdot k_{c,90} \cdot f_{c,90,d} \cdot b_K \cdot l_{ef}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\eta_w$ | Beiwert der Holzfeuchte | – | Vorgabe |
| $k_{c,90}$ | – | – | Zwischenwert |
| $f_{c,90,d}$ | – | N/mm² | Zwischenwert |
| $b_K$ | – | mm | Zwischenwert |
| $l_{ef}$ | – | mm | [[Wirksame Länge unter Querdruck]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  R_{c,90,d} &= \eta_w \cdot k_{c,90} \cdot f_{c,90,d} \cdot b_K \cdot l_{ef} \\
  &= 1 \cdot 1.25 \cdot 1.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 190\,\mathrm{mm} \\
  &= 49.9\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_druck#Querdruck|Querdruck._anhang]]

## Themen

- [[Druck zwischen den Hölzern]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Statt die Festigkeit mit dem Vorholz zu erhöhen, wird hier die Fläche länger.
Das hilft kurzen Auflagern am meisten, weil dort 30 mm viel ausmachen. Der
Beiwert gilt für Flächen, die weit genug auseinander liegen.
