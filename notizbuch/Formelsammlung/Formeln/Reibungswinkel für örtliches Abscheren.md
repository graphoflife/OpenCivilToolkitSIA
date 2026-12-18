---
erzeugt: 0d4f9d535cb9
art: formel
tags: [formel]
normstelle: ["Kap. 9.2.7, 12.5", "Kap. 9.2.7"]
---
> [!info] Normstellen
> Kap. 9.2.7, 12.5 · Kap. 9.2.7

*In der Herleitung: «Reibungswinkel für örtliches Abscheren»*

$$
\varphi^{*} = \tfrac{2}{3} \cdot \varphi'_{k,3}
$$

*In der Herleitung: «Reibungswinkel für örtliches Abscheren»*

$$
\varphi^{*}_k = \tfrac{2}{3} \cdot \varphi'_k
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\varphi'_{k,3}$ | Reibungswinkel der Schicht 3, charakteristisch | ° | Zwischenwert |
| $\varphi'_k$ | Reibungswinkel, charakteristisch | ° | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\varphi^{*} = \tfrac{2}{3} \cdot \varphi'_{k,3} = \tfrac{2}{3} \cdot 36{}^{\circ} = 24{}^{\circ}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\varphi^{*}_k = \tfrac{2}{3} \cdot \varphi'_k = \tfrac{2}{3} \cdot 35{}^{\circ} = 23.33{}^{\circ}
$$

## Im Code

- [[opencivil.geotechnik.fundament#_zwei_drittel|_zwei_drittel]]
- [[opencivil.pfahl.aussen#AeussererWiderstand|AeussererWiderstand._fuss_drainiert]]

## Themen

- [[Äusserer Pfahlwiderstand]]
- [[Fundament]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Bis der Boden unter dem Fuss ganz bricht, müsste sich der Pfahl stark setzen;
vorher schert der Boden nur rings um den Fuss ab. Das Buch rechnet dafür mit
zwei Dritteln von Reibungswinkel und Kohäsion und empfiehlt diese Werte für
den Spitzendruck von Pfählen (Kap. 9.2.7, 12.5). Aus 36° werden 24°, und N_q
sinkt von 37.8 auf 9.6 – auf ein Viertel.

Das Buch sieht dann keine weitere Sicherheit am Spitzendruck vor. Hier gelten
η_a und γ_M,a der Norm trotzdem – nach Vorgabe, nicht nachgeschlagen.

Auch der Grundbruch rechnet so, wenn beim Boden «Abscheren: örtlich»
gewählt ist. Unter Einzel- und Streifenfundamenten, schlaffen Platten und
Bauwerken ohne genügende Steifigkeit rät das Buch dazu, oder zu einer
Breite von etwa $b/2$ (Kap. 9.2.7). In seinem Beispiel 17.14 ergibt der
Streifen mit allgemeinem Abscheren $\sigma_f \approx 310$ kN/m², örtlich
mit 24° nur 65.6 kN/m². Im Grundbruch gelten die zwei Drittel am
charakteristischen Wert, vor dem Partialfaktor, und am Winkel selbst wie
im Buch (36° → 24°), nicht an seinem Tangens (nach Vorgabe, nicht
nachgeschlagen). Den Gleitkörper misst der ganze Winkel
([[Reibungswinkel des Gleitkörpers]]).
