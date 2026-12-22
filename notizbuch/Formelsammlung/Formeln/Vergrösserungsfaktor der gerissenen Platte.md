---
erzeugt: ea7b34a4e662
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.4.3.2.5, (104)"
---
> [!info] Normstelle
> SIA 262:2025, 4.4.3.2.5, (104)

*In der Herleitung: «Vergrösserungsfaktor, gerissen – allgemein»*

$$
\omega_{II} = \frac{w}{w_c} = \frac{1 - 20 \cdot \rho'}{10 \cdot \rho^{0.7}} \cdot \left(0.75 + 0.1 \cdot \varphi\right) \cdot \left(\frac{h}{d}\right)^{3} \qquad \rho = \frac{A_s}{b \cdot d} \qquad \rho' = \frac{A_s'}{b \cdot d}
$$

*In der Herleitung: «Vergrösserungsfaktor, gerissen, Zug unten»*

$$
\omega_{II} = \frac{1 - 20 \cdot \rho'_{u}}{10 \cdot \rho_{u}^{0.7}} \cdot \left(0.75 + 0.1 \cdot \varphi\right) \cdot \left(\frac{h}{d_{2,x}}\right)^{3}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\rho'_{u}$ | – | – | [[Bewehrungsgehalt der Gegenseite]] |
| $\rho_{u}$ | – | – | [[Bewehrungsgehalt]] |
| $\varphi$ | Kriechzahl | – | Zwischenwert |
| $h$ | Plattendicke | mm | Vorgabe |
| $d_{2,x}$ | – | mm | [[Statische Höhe]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  \omega_{II} &= \frac{1 - 20 \cdot \rho'_{u}}{10 \cdot \rho_{u}^{0.7}} \cdot \left(0.75 + 0.1 \cdot \varphi\right) \cdot \left(\frac{h}{d_{2,x}}\right)^{3} \\
  &= \frac{1 - 20 \cdot 0.0031}{10 \cdot 0.01008^{0.7}} \cdot \left(0.75 + 0.1 \cdot 2\right) \cdot \left(\frac{300\,\mathrm{mm}}{243.1\,\mathrm{mm}}\right)^{3} \\
  &= 4.18
\end{aligned}
$$

## Gebraucht von

- [[Vergrösserungsfaktor der Durchbiegung]]

## Im Code

- [[opencivil.nachweis.verformung#Vergroesserungsfaktor.rechne|Vergroesserungsfaktor.rechne]]

## Themen

- [[Verformung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ist die Platte weitgehend gerissen, trägt im Zug nur noch die Bewehrung, und
die Platte ist viel weicher als der volle Betonquerschnitt.

- $\rho$, der Bewehrungsgehalt der gezogenen Seite, steht im Nenner: mehr
  Zugbewehrung macht den gerissenen Querschnitt steifer.
- $\rho'$ gehört zur Gegenseite und mindert den Faktor: gedrückte Bewehrung
  hält die Druckzone gegen das Kriechen. Beide Gehalte beziehen sich auf
  dasselbe $b \cdot d$, das der gezogenen Seite
  ([[Bewehrungsgehalt der Gegenseite]]); ab $\rho' = 5\,\%$ würde der
  Faktor negativ, dort gibt es keinen Nachweis.
- $0.75 + 0.1\,\varphi$ ist der Anteil des Kriechens, mit der Kriechzahl, die
  oben im Fenster «Verformung» steht.
- $(h/d)^3$ rechnet die Steifigkeit von der statischen Höhe auf die ganze
  Dicke um.

Stark bewehrt gibt die Formel weniger als das Kriechen allein. Dann gilt die
[[Vergrösserungsfaktor der ungerissenen Platte|ungerissene Platte]].
