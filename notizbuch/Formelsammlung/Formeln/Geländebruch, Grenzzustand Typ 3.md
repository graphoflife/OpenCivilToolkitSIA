---
erzeugt: 028304977b4c
art: formel
tags: [formel]
normstelle: "SIA 267:2013, 5.2.1, 5.4.4.1, Gl. (19)"
---
> [!info] Normstelle
> SIA 267:2013, 5.2.1, 5.4.4.1, Gl. (19)

*In der Herleitung: «Bemessungskriterium des Grenzzustands Typ 3»*

$$
E_d \le R_d + \Delta R_d
$$

## Im Code

- [[opencivil.boeschung.nachweis#Gelaendebruch.ansatz|Gelaendebruch.ansatz]]

## Themen

- [[Böschung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein Geländebruch ist ein Grenzzustand Typ 3 nach SIA 267, 5.2.1: der Boden
ist zugleich, was trägt, und was einwirkt. Die Festigkeit geht darum mit
ihren Bemessungswerten ein, das Gewicht ohne Faktor. Gl. (19) stellt die
Scherkräfte, die den Gleitkörper längs der Gleitfläche treiben, $E_d$
([[Treibende Kräfte eines Gleitkreises]], beim Polygon
[[Treibende Kräfte eines Gleitpolygons]]), dem Widerstand dort gegenüber,
$R_d$ ([[Scherwiderstand längs der Gleitfläche]]). Was eine Wand oder ein Anker
zusätzlich trägt, steht als $\Delta R_d$ daneben; solange das Werkzeug beide
nicht kennt, ist es null.

Die Partialfaktoren der Festigkeit stehen in Tabelle 1 (5.3.2.2):
$\tan\varphi'_k$ durch 1.2, $c'_k$ und $s_{u,k}$ durch 1.5. Der
Widerstandsbeiwert $\gamma_R$ (5.3.5.4) ist in der Regel 1.0; höher setzt
man ihn, wo das Modell den Bruch nur grob trifft. Jeder Gleitkreis und
jedes Gleitpolygon gibt einen eigenen Nachweis, und in der Zusammenfassung
steht der mit dem kleinsten [[Erfüllungsgrad]].
