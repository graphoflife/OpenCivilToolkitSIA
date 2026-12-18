---
erzeugt: 739bbe476577
art: formel
tags: [formel]
normstelle: "Kap. 14.5"
---
> [!info] Normstelle
> Kap. 14.5

$$
E_a(\vartheta) = \frac{G \cdot \sin(\vartheta - \varphi') - c' \cdot l \cdot \cos\varphi'}{\cos(\vartheta - \varphi' - \delta + \alpha)} \rightarrow \max
$$

## Im Code

- [[opencivil.erddruck.herleitung#_gleitflaeche|_gleitflaeche]]

## Themen

- [[Erddruck]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Jede Neigung $\vartheta$ gibt aus dem Gleichgewicht des Keils einen
Erddruck. Die Wand muss den Keil halten, der am stärksten drückt: der
aktive Erddruck ist der grösste über alle $\vartheta$ (Kap. 14.5). Ohne
Kohäsion ist es derselbe Keil, aus dem $K_a$ nach Coulomb kommt
([[Beiwert des aktiven Erddrucks nach Coulomb]]), und $\vartheta$ hängt
weder von $\gamma$ noch von $H$ ab: an einer glatten, lotrechten Wand
unter waagrechtem Gelände ist $\vartheta = 45^\circ + \varphi'/2$, mit
$\varphi' = 30^\circ$ also 60°; an einer rauen mit $\delta = 20^\circ$
sind es 56.0°. Mit $\gamma = 20$ kN/m³ und $H = 4$ m gibt dieser Keil
47.6 kN/m, genau $\tfrac12 \cdot \gamma \cdot H^2 \cdot K_a$.

Das Werkzeug sucht $\vartheta$ je Schicht ohne Kohäsion und rechnet die
Kohäsion danach für sich, mit $2 \cdot c'_k \cdot \sqrt{K_{ah}}$
([[Aktiver Erddruck über die Tiefe]]). In einer undrainierten Schicht
hängt ohne Reibung nur der Anteil der Kohäsion an $\vartheta$; dort ist
$\vartheta$ die Neigung, unter der sie am wenigsten trägt.
