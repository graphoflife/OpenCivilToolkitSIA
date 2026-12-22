---
erzeugt: 8c1995eab64e
art: formel
tags: [formel]
normstelle: "Kap. 11.3"
---
> [!info] Normstelle
> Kap. 11.3

$$
K = \frac{1}{12} \cdot \frac{E_{cm}}{M_E} \cdot \left(\frac{h_F}{B}\right)^{3}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $E_{cm}$ | Mittelwert des Elastizitätsmoduls | N/mm² | [[Mittelwert des Elastizitätsmoduls]] |
| $M_E$ | Zusammendrückungsmodul des Baugrunds | MN/m² | Zwischenwert |
| $h_F$ | Dicke der Fussplatte | m | Vorgabe |
| $B$ | Breite der Sohle | m | [[Breite der Sohle einer Winkelstützmauer]], Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
K = \frac{1}{12} \cdot \frac{E_{cm}}{M_E} \cdot \left(\frac{h_F}{B}\right)^{3} = \frac{1}{12} \cdot \frac{33620\,\mathrm{N}/\mathrm{mm}^{2}}{100\,\mathrm{MN}/\mathrm{m}^{2}} \cdot \left(\frac{0.4\,\mathrm{m}}{3.1\,\mathrm{m}}\right)^{3} = 0.0602
$$

## Im Code

- [[opencivil.fundament.herleitung#steifigkeit_schreiben|steifigkeit_schreiben]]

## Themen

- [[Stützmauer]]
- [[Fundament]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Alle Nachweise des Fundaments rechnen mit einer ebenen Sohlpressung. Das
stimmt, solange sich das Fundament unter der Last kaum verbiegt, solange es
also steif ist gegenüber dem Boden; ein weiches drückt unter der Stütze
stärker als am Rand. $K$ vergleicht die Biegesteifigkeit des Fundaments,
$E_{cm} \cdot h^3/12$, mit der Steifigkeit des Bodens über die Länge,
$M_E \cdot B_x^3$. $E_{cm}$ in N/mm² und $M_E$ in MN/m² sind dieselbe
Einheit: $K$ ist eine reine Zahl.

Ab $K = 0.1$ gilt das Fundament als starr (Kap. 11.3). Darunter
sagt es ein Hinweis, und die [[Setzung]], die das Fundament bindet, rechnet
schlaff. So ist es im Beispiel, einer 0.4 m dicken und 3.1 m breiten
Fussplatte auf Moräne: $K = 0.06$. Gerechnet wird je Richtung mit der Länge der
Sohle in dieser Richtung, am Streifen nur quer. Beim Anzug zählt statt $h$
die mittlere Dicke $V_F/A$ – nach Vorgabe, nicht nachgeschlagen.
