---
erzeugt: 4ef9b949b62c
art: formel
tags: [formel]
normstelle: "Buch, Kap. 9.1.6"
---
> [!info] Normstelle
> Buch, Kap. 9.1.6

*In der Herleitung: «Vereinfachtes Verfahren nach Janbu»*

$$
F = \frac{1}{E - \Delta R_d} \sum \frac{c \cdot \Delta x + (G + V - u \cdot \Delta x) \cdot \tan\varphi}{n_{\alpha}} \qquad n_{\alpha} = \cos^2\alpha \cdot \left(1 + \frac{\tan\varphi \cdot \tan\alpha}{F}\right)
$$

## Im Code

- [[opencivil.boeschung.nachweis#Gelaendebruch.ansatz|Gelaendebruch.ansatz]]

## Themen

- [[Böschung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein Polygonzug hat keinen Mittelpunkt, um den sich Momente nehmen liessen.
Das vereinfachte Verfahren nach Janbu verlangt darum nur, dass die Kräfte
im Gleichgewicht sind: so gilt es für jede Form der Gleitfläche. Wie bei
Bishop ([[Sicherheit eines Gleitkreises nach Bishop]]) stützen sich die
Lamellen nur waagrecht; aus dem Gleichgewicht jeder Lamelle in der
Senkrechten folgt die Normalkraft an ihrer Sohle, aus der Summe der Kräfte
waagrecht $F$. Weil in $n_{\alpha}$ die Reibung bei $F$ steckt, setzt das
Werkzeug ein: es beginnt mit $n_{\alpha} = 1$ und hört auf, wenn sich $F$
um weniger als 0.0001 ändert; die Herleitung zeigt die Schritte.

Was die Annahme an Kräften zwischen den Lamellen weglässt, schätzt Janbu
mit einem Korrekturfaktor $f_0$ ab, der $F$ um einige Prozent hebt (Bild
9.1.16 des Buchs). Das Werkzeug setzt ihn nicht ein – nach Vorgabe, nicht
nachgeschlagen: ohne ihn liegt $F$ auf der sicheren Seite. Auf fast
derselben Fläche ist $F$ nach Janbu darum kleiner als nach Bishop, am Hang
des Prüfprojekts um gut zehn Prozent.

Wie $m_{\alpha}$ bei Bishop zählt $n_{\alpha} = \cos\alpha \cdot m_{\alpha}$
am Fuss mindestens mit 0.2. Oben, wo die Gleitfläche steil abfällt, geht
$n_{\alpha}$ ebenso gegen null; in einem Boden mit Kohäsion zöge eine
schmale Lamelle dann rechnerisch an der Gleitfläche und trüge fast den
ganzen Widerstand. Fiele $n_{\alpha}$ dort unter 0.2, hält sie darum
höchstens, was ihr Gewicht trägt,
$R_i = F \cdot (G + V) / (\sin\alpha \cdot \cos\alpha)$ – nach Vorgabe,
nicht nachgeschlagen. Ist die Gleitfläche eben, alle Lamellen gleich
geneigt, gibt Janbu genau das Gleichgewicht des starren Keils.

$\Delta R_d$ ist, was Wände und Anker halten; es mindert, was treibt
([[Geländebruch, Grenzzustand Typ 3]]).
