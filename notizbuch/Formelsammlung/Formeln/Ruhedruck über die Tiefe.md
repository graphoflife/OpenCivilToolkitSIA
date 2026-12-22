---
erzeugt: 27e8f742e640
art: formel
tags: [formel]
normstelle: "SIA 261:2020, 4.3.2.4, Gl. (5)"
---
> [!info] Normstelle
> SIA 261:2020, 4.3.2.4, Gl. (5)

*In der Herleitung: «Ruhedruck»*

$$
e_{0h} = K_{0h} \cdot (\sigma'_v + q), \quad e_{0v} = e_{0h} \cdot \tan(\delta - \alpha)
$$

## Im Code

- [[opencivil.erddruck.herleitung#_verlauf|_verlauf]]

## Themen

- [[Erddruck]]
- [[Stützmauer]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Je Tiefe der Ruhedruck: $K_{0h}$ mal die wirksame Spannung samt Auflast
(SIA 261:2020, 4.3.2.4, Gl. (5)). Er rechnet ohne Kohäsion – die
Festigkeit des Bodens wird erst geweckt, wenn er nachgibt – und ohne
$f_q$, denn es gibt keinen Keil. Mit $K_0 = 0.5$,
$\sigma'_v = 40$ kN/m² und $q = 10$ kN/m² drückt der Boden mit
$0.5 \cdot (40 + 10) = 25$ kN/m².

An einer rauen Wand wirkt er parallel zum Gelände, $\delta = \beta$; an
einer lotrechten Wand unter waagrechtem Gelände also waagrecht,
$e_{0v} = 0$. Für den Nachweis der Tragsicherheit gilt er an einer Wand,
die sich nicht oder kaum verschieben kann (SIA 261:2020, 4.3.1.4,
Tabelle 1).
