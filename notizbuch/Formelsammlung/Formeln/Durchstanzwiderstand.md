---
erzeugt: 64b60f3aeab5
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.3.6.3.1, (58)"
---
> [!info] Normstelle
> SIA 262:2025, 4.3.6.3.1, (58)

*In der Herleitung: «Durchstanzwiderstand ohne Durchstanzbewehrung»*

$$
V_{Rd,c} = k_r \cdot \tau_{cd} \cdot d_v \cdot k_e \cdot u
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $k_r$ | – | – | [[Beiwert k_r]] |
| $\tau_{cd}$ | – | N/mm² | Zwischenwert |
| $d_v$ | – | mm | [[Mittlere statische Höhe]] |
| $k_e$ | – | – | [[Beiwert k_e]] |
| $u$ | – | m | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  V_{Rd,c} &= k_r \cdot \tau_{cd} \cdot d_v \cdot k_e \cdot u \\
  &= 0.732 \cdot 1.0954\,\mathrm{N}/\mathrm{mm}^{2} \cdot 534\,\mathrm{mm} \cdot 0.659 \cdot 3.278\,\mathrm{m} \\
  &= 925.7\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.fundament.durchstanzen#_widerstand_schreiben|_widerstand_schreiben]]

## Themen

- [[Durchstanzen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ohne Durchstanzbewehrung trägt allein der Beton die Last der Stütze durch den
Nachweisschnitt, $d_v/2$ um die Stütze (SIA 262:2025, 4.3.6.2.2). Sein
Widerstand ist die Schubspannung $\tau_{cd}$, mal $k_r$ für die Rotation, über
die Fläche $d_v \cdot k_e \cdot u$ des Schnitts (SIA 262:2025, 4.3.6.3.1,
(58)). Im Beispiel 925.7 kN gegen die
[[Massgebende Querkraft beim Durchstanzen|massgebende Querkraft]] von
690.5 kN.

Beim Anzug wird das Fundament nach aussen dünner: dort legt das Werkzeug
weitere Schnitte auf die Schräge, je mit der kleinsten Höhe auf dem Schnitt,
und der ungünstigste zählt. Die Rotation rechnet es mit $m_{sd}/m_{Rd} = 1$
([[Massgebende Rotation]]), nach Vorgabe, nicht nachgeschlagen. Reicht der
Widerstand nicht, braucht es Durchstanzbewehrung oder ein höheres Fundament.
