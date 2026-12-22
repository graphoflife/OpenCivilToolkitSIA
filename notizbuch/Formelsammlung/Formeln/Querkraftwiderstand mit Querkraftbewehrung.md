---
erzeugt: c6d3202c1ade
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.3.3.4.2; 4.3.3.4.3, (45); 4.3.3.4.6, (47)"
---
> [!info] Normstelle
> SIA 262:2025, 4.3.3.4.2; 4.3.3.4.3, (45); 4.3.3.4.6, (47)

*In der Herleitung: «Ansatz»*

$$
V_{Rd,s} = \frac{A_{\varnothing,V}}{s_{V,x} \cdot s_{V,y}} \cdot 0.9 \cdot d \cdot f_{yd} \cdot \cot\alpha \qquad V_{Rd,c} = 0.9 \cdot d \cdot k_c \cdot f_{cd} \cdot \sin\alpha \cdot \cos\alpha
$$

*In der Herleitung: «Querkraftwiderstand»*

$$
V_{Rd,x} = \min\left[V_{Rd,s};\ V_{Rd,c}\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $V_{Rd,s}$ | – | kN/m | [[Widerstand der Bügel]] |
| $V_{Rd,c}$ | – | kN/m | [[Widerstand der Druckdiagonalen]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  V_{Rd,x}(M_{Ed} = 150\,\mathrm{kNm},\ N_{Ed} = 0\,\mathrm{kN}) &= \min\left[V_{Rd,s};\ V_{Rd,c}\right] \\
  &= \min\left[207\,\mathrm{kN}/\mathrm{m};\ 1042\,\mathrm{kN}/\mathrm{m}\right] \\
  &= 207\,\mathrm{kN}/\mathrm{m}
\end{aligned}
$$

## Im Code

- [[opencivil.nachweis.querkraft_buegel#QuerkraftMitBuegeln|QuerkraftMitBuegeln._protokoll_ansatz_buegel]]
- [[opencivil.nachweis.querkraft_buegel#protokoll_mit_buegeln|protokoll_mit_buegeln]]

## Themen

- [[Querkraft]]
- [[Kennzahlen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Das Fachwerkmodell: die Bügel ziehen, der Beton drückt in schrägen
Diagonalen, die Längsbewehrung bildet den Gurt. Der innere Hebelarm ist
$0.9\,d$. Die Neigung $\alpha$ der Diagonalen gegen die Plattenebene ist
nicht vorgegeben:

- je flacher die Diagonale, desto mehr Bügel schneidet ein Schnitt – der
  [[Widerstand der Bügel]] wächst mit $\cot\alpha$;
- desto schmaler aber auch die Druckstrebe – der
  [[Widerstand der Druckdiagonalen]] fällt unter 45° mit
  $\sin\alpha\,\cos\alpha$.

Das Werkzeug sucht ganzgradig zwischen $\alpha_{min}$ und $\alpha_{max}$ die
Neigung, bei der das Kleinere der beiden am grössten ist. Bei Normalzug
steilt sich die Diagonale auf: die Neigung ist dann mindestens 40°. Wählen
lassen sich 25° bis 45°; flacher als 30° gilt nur bei deutlichem Längsdruck
(SIA 262:2025, 4.3.3.3.3). Ein Betonanteil wie ohne Bügel kommt nicht hinzu.
