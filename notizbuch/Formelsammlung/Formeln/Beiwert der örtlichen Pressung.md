---
erzeugt: b935c1e8994e
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.2.1.11, (32)"
---
> [!info] Normstelle
> SIA 262:2025, 4.2.1.11, (32)

$$
k_c = \min\left[3.0;\ \max\left[1;\ \sqrt{\frac{A_{c1}}{A_{c0}}}\right]\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $A_{c1}$ | – | m² | Zwischenwert |
| $A_{c0}$ | – | m² | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
k_c = \min\left[3.0;\ \max\left[1;\ \sqrt{\frac{A_{c1}}{A_{c0}}}\right]\right] = \min\left[3.0;\ \max\left[1;\ \sqrt{\frac{0.25\,\mathrm{m}^{2}}{0.09\,\mathrm{m}^{2}}}\right]\right] = 1.667
$$

## Gebraucht von

- [[Druckfestigkeit unter einer Fussplatte]]
- [[Erhöhte Druckfestigkeit]]

## Im Code

- [[opencivil.nachweis.oertliche_pressung#beiwert_schreiben|beiwert_schreiben]]

## Themen

- [[Verbindungen]]
- [[Örtliche Pressung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Unter einer Stütze drückt die Last zunächst nur auf deren Fläche $A_{c0}$.
Weil der Beton ringsum die gedrückte Zone seitlich hält, verträgt er dort mehr
als $f_{cd}$ – umso mehr, je grösser die Fläche $A_{c1}$, über die sich die
Last im Fundament verteilen kann. Der Beiwert ist die Wurzel aus dem
Verhältnis der beiden Flächen, höchstens 3.0 und nie unter eins
(SIA 262:2025, 4.2.1.11, (32)); im Beispiel $\sqrt{0.36/0.16} = 1.5$.

Die Verteilfläche wächst wie in Figur 15: ihre eine Seite auf
$a_1 = \min\left[B;\ h\right]$, mit $B$ der Seite des Fundaments, die andere
um gleich viel, $b_1 = b_0 + a_1 - a_0$ ([[Seite der Verteilfläche]]). Eine
runde Stütze wächst sinngemäss als Kreis, unter einer Wand wächst nur die
Breite. Dass Querdruck oder Bewehrung die Querzugkräfte aufnehmen, die das
Ausbreiten weckt, setzt das Werkzeug voraus.
