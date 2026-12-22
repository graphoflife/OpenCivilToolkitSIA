---
erzeugt: d6c36cd7cc8b
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 6.2.4.3, (83)"
---
> [!info] Normstelle
> SIA 263:2013, 6.2.4.3, (83)

*In der Herleitung: «Steg des Trägers: ein Block reisst aus, unter V»*

$$
R_{Rd,w,b} = \frac{0.9 \cdot f_u \cdot A_{t,w,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,w,b}}{\gamma_{M2}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_u$ | Zugfestigkeit | N/mm² | Vorgabe |
| $A_{t,w,b}$ | – | mm² | [[Nettofläche einer Risslinie]] |
| $f_y$ | Streckgrenze | N/mm² | Vorgabe |
| $A_{v,w,b}$ | – | mm² | [[Bruttofläche einer Scherlinie]] |
| $\gamma_{M2}$ | Widerstandsbeiwert für Verbindungsmittel und Nettoquerschnitt | – | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  R_{Rd,w,b} &= \frac{0.9 \cdot f_u \cdot A_{t,w,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,w,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 206\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 1415\,\mathrm{mm}^{2}}{1.25} \\
  &= 307.6\,\mathrm{kN}
\end{aligned}
$$

## Gebraucht von

- [[Ausnützung, linear zusammengezählt]]

## Im Code

- [[opencivil.verbindungen.nachweise#Lochriss._riss|Lochriss._riss]]

## Themen

- [[Riss durch die Löcher]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein Stück des Blechs reisst mit den Schrauben heraus: quer zur Kraft reisst es
auf Zug, längs der Kraft schert es ab. Der Zuganteil rechnet mit der Fläche
ohne die Löcher und $f_u$, der Schubanteil mit der vollen Fläche und $f_y$: bis
die Zuglinie reisst, fliesst die Scherlinie schon.

Am Trägersteg geht der Block von der untersten Schraube bis zum oberen Flansch,
weil der Träger dort nicht ausgeklinkt ist.
