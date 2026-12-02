---
erzeugt: f9706ff80784
art: formel
tags: [formel]
normstelle: "Buch, Kap. 9.1.5"
---
> [!info] Normstelle
> Buch, Kap. 9.1.5

*In der Herleitung: «Vereinfachtes Verfahren nach Bishop»*

$$
F = \frac{1}{E - \Delta R_d} \sum \frac{c \cdot \Delta x + (G + V - u \cdot \Delta x) \cdot \tan\varphi}{m_{\alpha}} \qquad m_{\alpha} = \cos\alpha \cdot \left(1 + \frac{\tan\varphi \cdot \tan\alpha}{F}\right)
$$

## Im Code

- [[opencivil.boeschung.nachweis#_kreisansatz|_kreisansatz]]

## Themen

- [[Böschung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Das vereinfachte Verfahren nach Bishop nimmt an, dass sich die Lamellen nur
waagrecht stützen. Aus dem Gleichgewicht jeder Lamelle in der Senkrechten
folgt dann die Normalkraft an ihrer Sohle, und weil darin schon die Reibung
steckt, die bei $F$ wirkt, steht $F$ auf beiden Seiten der Gleichung. Das
Werkzeug beginnt mit $F$ nach Fellenius
([[Sicherheit eines Gleitkreises nach Fellenius]]) und setzt ein, bis sich
$F$ um weniger als 0.0001 ändert; die Herleitung zeigt die Schritte.

Wo die Sohle steil ansteigt, $\alpha < 0$, kann $m_{\alpha}$ gegen null
gehen und der Widerstand der Lamelle über alle Grenzen wachsen. Dort zählt
$m_{\alpha}$ mindestens mit 0.2 – nach Vorgabe, nicht nachgeschlagen –, und
die Herleitung nennt die Lamellen. Undrainiert, mit $\varphi = 0$, ist
$m_{\alpha} = \cos\alpha$: Bishop rechnet wie Fellenius. Ganz unter Wasser
rechnet Bishop wie mit der [[Raumlast unter Auftrieb]], denn
$u \cdot \Delta x$ hebt auf, was das Wasser zu $G + V$ beiträgt.

$\Delta R_d$ ist, was Wände und Anker halten; es mindert, was treibt
([[Geländebruch, Grenzzustand Typ 3]]).
