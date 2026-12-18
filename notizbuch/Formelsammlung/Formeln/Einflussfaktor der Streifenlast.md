---
erzeugt: d21b82eb3fdf
art: formel
tags: [formel]
normstelle: "Kap. 3.5; Anhang, Tabelle A1"
---
> [!info] Normstelle
> Kap. 3.5; Anhang, Tabelle A1

*In der Herleitung: «Einflussfaktor des Streifens: die Eckformel, wenn die Länge a gegen unendlich geht – je Seite des Punktes zwei Rechtecke, nach beiden Richtungen längs»*

$$
\begin{aligned} \lim_{a \to \infty} \frac{a \, b}{z \, R} &= \frac{b}{z} \qquad \lim_{a \to \infty} \frac{a \, b \, z}{R \left(a^2 + z^2\right)} = 0 \qquad \lim_{a \to \infty} \frac{a \, b \, z}{R \left(b^2 + z^2\right)} = \frac{b \, z}{b^2 + z^2} \\ J_{E,\infty}(b) &= \lim_{a \to \infty} J_E(a, b) = \frac{1}{2\pi} \left[\arctan\frac{b}{z} + \frac{b \, z}{b^2 + z^2}\right] \\ J &= 2 \left[J_{E,\infty}(y) + J_{E,\infty}(B - y)\right] \end{aligned}
$$

## Im Code

- [[opencivil.geotechnik.setzung#Setzung._punkt_am_streifen|Setzung._punkt_am_streifen]]

## Themen

- [[Setzung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein Streifen ist ein Rechteck ohne Enden. Die Eckformel des Rechtecks
(Anhang, Tabelle A1) hat dafür einen Grenzwert: mit $a \to \infty$ fällt
der Teil mit $a^2 + z^2$ im Nenner weg, und es bleibt ein Ausdruck in $b$
und $z$ allein. Die Lote durch den Punkt teilen den Streifen in Rechtecke,
je Seite zwei, die längs nach beiden Richtungen laufen; daher der Faktor 2.
Unter der Ecke eines sehr langen Rechtecks gibt Tabelle A1 in ihrer
letzten Spalte, $a/b = 100$, schon fast den Grenzwert; ein Test prüft das
und dass ein immer längeres Rechteck gegen den Streifen geht. Die
geschlossene Formel der Streifenlast in Kap. 3.5 gibt dasselbe.
