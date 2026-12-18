---
erzeugt: c01f49d1f8a5
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

$$
M_{Ed} = \gamma_{G,sup} \cdot g_m \cdot A_{ab} \cdot a_{ab}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\gamma_{G,sup}$ | Lastbeiwert des Gewichts, ungünstig | – | Vorgabe |
| $g_m$ | – | kN/m² | [[Gewicht je Fläche]] |
| $A_{ab}$ | – | m² | Zwischenwert |
| $a_{ab}$ | – | m | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  M_{Ed} &= \gamma_{G,sup} \cdot g_m \cdot A_{ab} \cdot a_{ab} \\
  &= 1.35 \cdot 26.7\,\mathrm{kN}/\mathrm{m}^{2} \cdot 0.3\,\mathrm{m}^{2} \cdot 1.032\,\mathrm{m} \\
  &= 11.1\,\mathrm{kNm}
\end{aligned}
$$

## Gebraucht von

- [[Erfüllungsgrad]]

## Im Code

- [[opencivil.fundament.biegung#ObereBewehrung.ein_teil|ObereBewehrung.ein_teil]]

## Themen

- [[Obere Bewehrung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Klafft die Fuge, liegt ein Teil der Sohle nicht mehr auf dem Boden. Das
Gewicht von Fundament und Auflast darüber hängt dann am Fundament wie an einem
Kragarm, der am Anschnitt der Stütze eingespannt ist, und zieht oben. Das
Moment ist diese Last mal ihr Hebel: $\gamma_{G,sup} \cdot g_m$ auf der
abgehobenen Fläche $A_{ab}$ jenseits des Anschnitts, am Abstand $a_{ab}$ ihres
Schwerpunkts – im Beispiel $1.35 \cdot 26.7 \cdot 0.3 \cdot 1.032 = 11.1$ kNm.

Wie weit die Fuge klafft, bestimmt das Werkzeug mit dem Gewicht unter
$\gamma_{G,inf}$, wo sie am weitesten aufgeht; die Last trägt es mit
$\gamma_{G,sup}$ und gleichmässig verteilt – nach Vorgabe, nicht
nachgeschlagen. Ohne obere Bewehrung ist der Nachweis dann nicht erfüllt.
