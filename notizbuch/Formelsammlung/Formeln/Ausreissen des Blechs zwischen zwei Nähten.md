---
erzeugt: 0b0ed7e10616
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 6.2.4.3, (83)"
---
> [!info] Normstelle
> SIA 263:2013, 6.2.4.3, (83)

*In der Herleitung: «Zug quer zwischen den Nähten, Schub längs neben ihnen»*

$$
R_{Rd,b} = \frac{t \cdot \left(0.9 \cdot f_u \cdot H + \frac{f_y}{\sqrt{3}} \cdot 2 \cdot l_S\right)}{\gamma_{M2}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $t$ | Dicke des Knotenblechs | mm | Vorgabe |
| $f_u$ | Zugfestigkeit | N/mm² | Vorgabe |
| $H$ | – | mm | Zwischenwert |
| $f_y$ | Streckgrenze | N/mm² | Vorgabe |
| $l_S$ | Länge jeder der vier Nähte am Rohr | mm | Vorgabe |
| $\gamma_{M2}$ | Widerstandsbeiwert für Verbindungsmittel und Nettoquerschnitt | – | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  R_{Rd,b} &= \frac{t \cdot \left(0.9 \cdot f_u \cdot H + \frac{f_y}{\sqrt{3}} \cdot 2 \cdot l_S\right)}{\gamma_{M2}} \\
  &= \frac{12\,\mathrm{mm} \cdot \left(0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 100\,\mathrm{mm} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 2 \cdot 160\,\mathrm{mm}\right)}{1.25} \\
  &= 1070.3\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_rohr#Blechblock.fall|Blechblock.fall]]

## Themen

- [[Block im Knotenblech]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Zieht das Rohr am Blech, kann das Stück zwischen den Nähten herausreissen: quer
reisst es auf Zug, längs neben den Nähten schert es ab. Beides zusammen hält
dagegen.
