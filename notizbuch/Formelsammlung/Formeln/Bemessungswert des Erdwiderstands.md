---
erzeugt: f9bb3549c3af
art: formel
tags: [formel]
normstelle: "SIA 267:2013, 5.3.5.5 bis 5.3.5.7, Gl. (13), (14)"
---
> [!info] Normstelle
> SIA 267:2013, 5.3.5.5 bis 5.3.5.7, Gl. (13), (14)

*In der Herleitung: «Erdwiderstand waagrecht»*

$$
R_{h,d} = \frac{E_{ph,G,k}}{\gamma_M}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $E_{ph,G,k}$ | – | kN/m | Zwischenwert |
| $\gamma_M$ | – | – | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
R_{h,d} = \frac{E_{ph,G,k}}{\gamma_M} = \frac{230.3\,\mathrm{kN}/\mathrm{m}}{1.4} = 164.5\,\mathrm{kN}/\mathrm{m}
$$

## Im Code

- [[opencivil.erddruck.herleitung#_bemessung|_bemessung]]

## Themen

- [[Erddruck]]
- [[Stützmauer]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Auf den Erdwiderstand stützt sich die Wand: er ist keine Einwirkung,
sondern ein Widerstand des Baugrunds. Gerechnet wird er mit den
charakteristischen Werten des Bodens und durch $\gamma_M = 1.4$ geteilt
(SIA 267:2013, 5.3.5.5 bis 5.3.5.7, Gl. (13), (14)); die Partialfaktoren
$\gamma_\varphi$ und $\gamma_c$ (SIA 267:2013, Tabelle 1) gehen nicht
ein. Zählt er als günstige Einwirkung, gilt dasselbe, $F_d = R_d$
(SIA 260:2013, Tabelle 1, Fussnote 4). Die veränderliche Auflast bleibt
weg: sie wirkt hier günstig und liegt nicht immer.

Zählen darf er nur, soweit die Verschiebung, die ihn weckt, zum Tragwerk
passt; sonst weniger, oder der Boden wird als Teil des Tragwerks
gerechnet (SIA 261:2020, 4.3.1.5). An einer rauen Wand schiebt er die
Wand nach oben: das geht nur, solange die lotrechten Kräfte an ihr, ihr
Gewicht mitgezählt, nach unten zeigen (Kap. 10.3; SIA 267:2013,
12.4.2.2). Hängt die Standfestigkeit an ihm, liegt die Sohle vor der
Wand um $\Delta a$ tiefer (SIA 267:2013, 12.4.2.1). Beides rechnet das
Werkzeug nicht; die Herleitung weist darauf hin.
