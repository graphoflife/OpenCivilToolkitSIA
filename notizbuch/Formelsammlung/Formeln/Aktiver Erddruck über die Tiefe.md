---
erzeugt: a2ed8087d039
art: formel
tags: [formel]
normstelle: "SIA 261:2020, 4.3.2.3, Gl. (3), (4)"
---
> [!info] Normstelle
> SIA 261:2020, 4.3.2.3, Gl. (3), (4)

*In der Herleitung: «Aktiver Erddruck»*

$$
e_{ah} = K_{ah} \cdot (\sigma'_v + f_q \cdot q) - 2 \cdot c'_k \cdot \sqrt{K_{ah}}, \quad e_{av} = e_{ah} \cdot \tan(\delta - \alpha)
$$

## Im Code

- [[opencivil.erddruck.herleitung#_verlauf|_verlauf]]

## Themen

- [[Stützmauer]]
- [[Erddruck]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Je Tiefe der Druck auf die Wand: der Beiwert mal die wirksame Spannung
samt Auflast, weniger was die Kohäsion trägt (SIA 261:2020, 4.3.2.3,
Gl. (3), (4)); der lotrechte Teil folgt aus dem waagrechten mit der
Neigung $\delta - \alpha$. Ob die Wand dieses Ziehen nach unten
aufnimmt, sagt das Gleichgewicht aller Kräfte parallel zu ihr
(SIA 261:2020, 4.3.2.3). Gerechnet wird mit den charakteristischen
Werten des Bodens (SIA 261:2020, 4.3.2.1, Gl. (2)); die Sicherheit kommt
erst mit dem Lastbeiwert dazu ([[Bemessungswert des Erddrucks]]). Die
Auflast zählt mit $f_q$ ([[Auflast am Keil nach Coulomb]]).

Mit $\varphi'_k = 30^\circ$ an einer rauen Wand ist $K_{ah} = 0.279$;
mit $c'_k = 5$ kN/m² zieht die Kohäsion
$2 \cdot 5 \cdot \sqrt{0.279} = 5.3$ kN/m² ab. In 2 m Tiefe, mit
$\gamma = 20$ kN/m³ und ohne Auflast, drückt der Boden also mit
$0.279 \cdot 40 - 5.3 = 5.9$ kN/m². Näher am Kopf gäbe die Formel einen
Zug, den der Boden nicht auf die Wand überträgt. Dort gilt nach Wahl ein
Mindestdruck von 5 kN/m² oder der Erddruck ohne Kohäsion, bis in die
Tiefe, in der der Rechenwert null wird (SIA 261:2020, 4.3.2.2). Den
Mindestdruck hält das Werkzeug, bis der Rechenwert 5 kN/m² erreicht; so
springt der Verlauf nicht – nach Vorgabe, nicht nachgeschlagen.
