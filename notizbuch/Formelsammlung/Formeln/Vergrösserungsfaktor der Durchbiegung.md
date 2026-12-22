---
erzeugt: a09f81fb4538
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.4.3.2.6"
---
> [!info] Normstelle
> SIA 262:2025, 4.4.3.2.6

*In der Herleitung: «Vergrösserungsfaktor, Zug unten»*

$$
\omega_w = \max\left(\omega_{I};\ \omega_{II}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\omega_{I}$ | Vergrösserungsfaktor, ungerissen | – | [[Vergrösserungsfaktor der ungerissenen Platte]] |
| $\omega_{II}$ | Vergrösserungsfaktor, gerissen | – | [[Vergrösserungsfaktor der gerissenen Platte]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\omega_w = \max\left(\omega_{I};\ \omega_{II}\right) = \max\left(3;\ 4.18\right) = 4.18
$$

## Gebraucht von

- [[Wirksame Durchbiegung]]

## Im Code

- [[opencivil.nachweis.verformung#Vergroesserungsfaktor.rechne|Vergroesserungsfaktor.rechne]]

## Themen

- [[Verformung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

$w_c$ ist die Durchbiegung, die man elastisch am ungerissenen Betonquerschnitt
rechnet, mit der Steifigkeit $E_{cm}$ – leicht zu bekommen, aber zu klein:
unter Dauerlast kriecht der Beton, und wo die Platte reisst, wird sie weicher.
Der Faktor $\omega_w = w/w_c$ schätzt, um wie viel beides die Durchbiegung
vergrössert.

Zwei Grenzen lassen sich rechnen: die Platte, die nirgends reisst
([[Vergrösserungsfaktor der ungerissenen Platte]]), und die, die weitgehend
gerissen ist ([[Vergrösserungsfaktor der gerissenen Platte]]). Die wahre
Durchbiegung liegt dazwischen. Gehalten wird das Grössere der beiden.

Meist ist das der gerissene Zustand. In einer stark bewehrten Platte ist es
der ungerissene: mit φ = 2, h/d = 1.2 und ohne Gegenbewehrung ab ρ = 1.6 %.
Ein Beispiel: h = 250 mm, ⌀ 26 alle 100 mm in d = 190 mm gibt gerissen 2.65,
ungerissen 3.0 – es gilt 3.0.

Eine Normalkraft kennt keiner der beiden. Druck verkleinert die Durchbiegung,
das liegt sicher. Zug vergrössert sie; steht die Platte unter Zug, sagt es ein
Hinweis.

Gerechnet wird in x, je Seite mit x-Bewehrung – einmal je Platte, nicht je
Fall. Der Faktor geht in die [[Wirksame Durchbiegung]] ein.
