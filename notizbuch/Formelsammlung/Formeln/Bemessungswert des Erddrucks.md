---
erzeugt: 1e4013001497
art: formel
tags: [formel]
normstelle: "SIA 260:2013, Tabelle 1"
---
> [!info] Normstelle
> SIA 260:2013, Tabelle 1

*In der Herleitung: «Erddruck waagrecht»*

$$
E_{h,d} = \gamma_{G,Q} \cdot (E_{h,G,k} + E_{h,Q,k})
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\gamma_{G,Q}$ | – | – | Zwischenwert |
| $E_{h,G,k}$ | – | kN/m | Zwischenwert |
| $E_{h,Q,k}$ | – | kN/m | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  E_{h,d} &= \gamma_{G,Q} \cdot (E_{h,G,k} + E_{h,Q,k}) \\
  &= 1.35 \cdot (39.3\,\mathrm{kN}/\mathrm{m} + 14.4\,\mathrm{kN}/\mathrm{m}) \\
  &= 72.5\,\mathrm{kN}/\mathrm{m}
\end{aligned}
$$

## Im Code

- [[opencivil.erddruck.herleitung#_bemessung|_bemessung]]

## Themen

- [[Erddruck]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Erddruck ist eine Einwirkung aus dem Baugrund: gerechnet mit den
charakteristischen Werten des Bodens (SIA 261:2020, 4.3.2.1, Gl. (2)),
bemessen mit dem Lastbeiwert (SIA 267:2013, 5.3.3.1); die
Partialfaktoren $\gamma_\varphi$ und $\gamma_c$ gehen nicht ein.
Ungünstig ist im Grenzzustand Typ 2 $\gamma_{G,Q} = 1.35$, auch für den
Teil aus der veränderlichen Auflast; günstig wären es 0.70
(SIA 260:2013, Tabelle 1). Jede Kraft geht mit all ihren Komponenten und
demselben Beiwert ein (SIA 267:2013, 5.4.1.2).

Steckt die Wand unten im Boden, gilt der Lastbeiwert nur über der
Aushubkote; darunter zählt der aktive Erddruck charakteristisch
(SIA 267:2013, 12.5.2.1, Gl. (77), (78), Figur 9). Das Werkzeug kennt
nur die Höhe der Wand und rechnet über die ganze mit $\gamma_{G,Q}$; die
Herleitung weist darauf hin.
