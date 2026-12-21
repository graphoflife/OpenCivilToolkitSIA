---
erzeugt: 9a2b2865da73
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.3.6.3.1, (58)"
---
> [!info] Normstelle
> SIA 262:2025, 4.3.6.3.1, (58)

$$
V_{Rd,c} = k_r \cdot \tau_{cd} \cdot d_P \cdot k_e \cdot u
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $k_r$ | – | – | [[Beiwert k_r]] |
| $\tau_{cd}$ | – | N/mm² | Zwischenwert |
| $d_P$ | – | mm | [[Statische Höhe der Bodenplatte]] |
| $k_e$ | – | – | [[Beiwert k_e]] |
| $u$ | – | m | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  V_{Rd,c} &= k_r \cdot \tau_{cd} \cdot d_P \cdot k_e \cdot u \\
  &= 0.816 \cdot 1.0954\,\mathrm{N}/\mathrm{mm}^{2} \cdot 238\,\mathrm{mm} \cdot 0.987 \cdot 2.856\,\mathrm{m} \\
  &= 599.8\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.fundament.durchstanzen#DurchstanzenPlatte.ein_teil|DurchstanzenPlatte.ein_teil]]

## Themen

- [[Durchstanzen der Bodenplatte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Liegt das Fundament als Vertiefung in einer Bodenplatte, kann die Stütze auch
durch die dünnere Platte daneben stanzen. Der Schnitt liegt dann in der
Platte, $0.5 \cdot d_P$ von der einspringenden Ecke, an der sie an die
Vertiefung stösst (SIA 262:2025, 4.3.6.2.7, Figur 24c), und es gilt dieselbe
Gleichung wie um die Stütze (SIA 262:2025, 4.3.6.3.1, (58)), nur mit der
[[Statische Höhe der Bodenplatte|statischen Höhe der Platte]] $d_P$.

Durch diesen Schnitt geht nur, was die Pressung unter der Sohle ausserhalb
von ihm trägt ([[Querkraft durch den Schnitt in der Platte]]). Die Rotation
rechnet wie innen, mit $r_s$ bis zum Rand der Sohle und
$m_{sd}/m_{Rd} = 1$, nur mit $d_P$ ([[Rotation des Fundaments]]) – nach
Vorgabe, nicht nachgeschlagen. Im Beispiel trägt die Platte 599.8 kN.
