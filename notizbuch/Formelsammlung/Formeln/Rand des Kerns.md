---
erzeugt: cf65b20b80e4
art: formel
tags: [formel]
normstelle: "Kap. 11.4"
---
> [!info] Normstelle
> Kap. 11.4

$$
\eta_{K,gr} = \frac{1}{6}
$$

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\eta_{K,gr} = \frac{1}{6} = 0.167
$$

## Im Code

- [[opencivil.geotechnik.ausmitte#kern_schreiben|kern_schreiben]]

## Themen

- [[Resultierende im Kern]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Im Gebrauch soll das Fundament mit der ganzen Sohle aufliegen: die Fuge
klafft nicht, die Resultierende liegt im Kern (SIA 267:2013, 8.5.4.7). Eine
Formel für seinen Rand $\eta_{K,gr}$ nennt die Norm nicht; sie folgt aus
der ebenen Pressung des Buchs (Kap. 11.4). An der am wenigsten gedrückten
Ecke ist
$\sigma = \frac{N}{A} \cdot \left(1 - 6 \cdot \frac{|e_x|}{B_x} - 6 \cdot \frac{|e_y|}{B_y}\right)$,
und das wird nicht zum Zug, solange $|e_x|/B_x + |e_y|/B_y \le 1/6$.

Der Kern des Rechtecks ist darum eine Raute mit den Spitzen bei $B/6$ auf
den Achsen; am Streifen gilt $|e| \le B/6$ ([[Kernweite am Streifen]]). Die
[[Ausmitte, bezogen auf den Kern des Rechtecks]] steht gegen diesen Rand,
im Beispiel 0.015 gegen 0.167. In der Tragsicherheit lässt das [[Kippen]]
mehr zu: dort darf die Fuge bis zur Achse klaffen.
