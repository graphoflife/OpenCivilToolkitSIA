---
erzeugt: 1134aad8abc7
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 6.2.4.3, (83)"
---
> [!info] Normstelle
> SIA 263:2013, 6.2.4.3, (83)

*In der Herleitung: «Der Block, der gegen den Rand hin ausreisst: gezogen zwischen den 2 Schrauben einer Reihe, geschert auf beiden Seiten»*

$$
R_{1,Rd} = \frac{0.9 \cdot f_{u} \cdot \left(w_1 - \left(n_1 - 1\right) \cdot d_0\right) \cdot t + \frac{f_{y}}{\sqrt{3}} \cdot 2 \cdot \left(\ell_1 + e_1\right) \cdot t}{\gamma_{M2}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_{u}$ | Zugfestigkeit | N/mm² | Vorgabe |
| $w_1$ | – | mm | Zwischenwert |
| $n_1$ | – | – | Zwischenwert |
| $d_0$ | – | mm | Zwischenwert |
| $t$ | – | mm | Zwischenwert |
| $f_{y}$ | Streckgrenze | N/mm² | Vorgabe |
| $\ell_1$ | – | mm | Zwischenwert |
| $e_1$ | – | mm | Zwischenwert |
| $\gamma_{M2}$ | Widerstandsbeiwert für Verbindungsmittel und Nettoquerschnitt | – | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  R_{1,Rd} &= \frac{0.9 \cdot f_{u,\text{S355}} \cdot \left(w_1 - \left(n_1 - 1\right) \cdot d_0\right) \cdot t + \frac{f_{y,\text{S355}}}{\sqrt{3}} \cdot 2 \cdot \left(\ell_1 + e_1\right) \cdot t}{\gamma_{M2,\text{S355}}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left(100\,\mathrm{mm} - \left(2 - 1\right) \cdot 14\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 2 \cdot \left(225\,\mathrm{mm} + 25\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm}}{1.25} \\
  &= 908.5\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_frei#Freierriss|Freierriss._schreiben]]

## Themen

- [[Riss und Fliessen neben den Fugen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Schrauben können ein ganzes Stück aus der Wand schieben: vorn reisst es
zwischen den Löchern einer Reihe, auf den Seiten wird es bis zum Rand geschert.
Die gezogene Fläche ist kurz und bricht, die gescherten sind lang und fliessen;
darum zählt vorn die Zugfestigkeit und auf den Seiten die Streckgrenze.
