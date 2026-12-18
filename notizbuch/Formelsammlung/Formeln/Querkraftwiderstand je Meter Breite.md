---
erzeugt: 4a3920880cb8
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.3.3.2.1, (35)"
---
> [!info] Normstelle
> SIA 262:2025, 4.3.3.2.1, (35)

*In der Herleitung: «Querkraftwiderstand»*

$$
v_{Rd} = k_d \cdot \tau_{cd} \cdot d_x
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $k_d$ | – | – | [[Beiwert für den Querkraftwiderstand]] |
| $\tau_{cd}$ | – | N/mm² | Zwischenwert |
| $d_x$ | – | mm | [[Statische Höhe]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
v_{Rd} = k_d \cdot \tau_{cd} \cdot d_x = 0.6856 \cdot 1.0954\,\mathrm{N}/\mathrm{mm}^{2} \cdot 542\,\mathrm{mm} = 407\,\mathrm{kN}/\mathrm{m}
$$

## Gebraucht von

- [[Querkraftwiderstand über die Breite]]

## Im Code

- [[opencivil.nachweis.querkraft_ohne_buegel#protokoll_ohne_buegel|protokoll_ohne_buegel]]

## Themen

- [[Querkraft]]
- [[Querkraft der Bodenplatte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Dieselbe Formel wie der
[[Querkraftwiderstand ohne Querkraftbewehrung]] der Platte
(SIA 262:2025, 4.3.3.2.1, (35)), hier als $v_{Rd}$ je Meter Breite
geschrieben: das Einzelfundament rechnet im Schnitt über seine ganze Breite,
und der [[Querkraftwiderstand über die Breite]] ist $v_{Rd}$ mal diese
Breite. Der Streifen bleibt je Meter. Der Beiwert $k_d$ hängt über die
Dehnung der Bewehrung am Schnitt vom Moment dort ab
([[Beiwert für den Querkraftwiderstand]]).

Im Beispiel $0.6856 \cdot 1.0954\,\mathrm{N/mm^2} \cdot 542\,\mathrm{mm} =
407$ kN/m. In der Bodenplatte neben einer Vertiefung gilt dieselbe Formel
mit der statischen Höhe der Platte; die Dehnung setzt das Werkzeug dort nach
Näherungsstufe 1 an, $\varepsilon_v = f_{yd}/E_s$
([[Dehnung der Bewehrung]]).
