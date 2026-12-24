---
erzeugt: 103b196336a5
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 6.9.2.1, (114)"
---
> [!info] Normstelle
> SIA 265:2012, 6.9.2.1, (114)

*In der Herleitung: «Kraft in der Strebe, bei der das Vorholz abschert»*

$$
R_{a,d} = \frac{\eta_w \cdot 0.8 \cdot f_{v,d} \cdot b_K \cdot a}{\cos \beta}
$$

*In der Herleitung: «Kraft in der Strebe, bei der das Vorholz abschert»*

$$
R_{a,d} = \frac{\eta_w \cdot 0.6 \cdot f_{v,d} \cdot b_K \cdot a}{\cos \beta}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\eta_w$ | Beiwert der Holzfeuchte | – | Vorgabe |
| $f_{v,d}$ | Bemessungswert der Schubfestigkeit | N/mm² | Vorgabe |
| $b_K$ | – | mm | Zwischenwert |
| $a$ | – | mm | [[Scherlänge vor einem einfachen Versatz]], [[Scherlänge vor einem doppelten Versatz]] |
| $\beta$ | Winkel zwischen Strebe und Gurt | ° | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
R_{a,d} = \frac{\eta_w \cdot 0.8 \cdot f_{v,d} \cdot b_K \cdot a}{\cos \beta} = \frac{1 \cdot 0.8 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 267\,\mathrm{mm}}{\cos 45{}^{\circ}} = 76\,\mathrm{kN}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  R_{a,d} &= \frac{\eta_w \cdot 0.6 \cdot f_{v,d,\text{C24}} \cdot b_K \cdot a}{\cos \beta} \\
  &= \frac{0.8 \cdot 0.6 \cdot 1.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 408\,\mathrm{mm}}{\cos 45{}^{\circ}} \\
  &= 58.2\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_versatz#Versatzgurt|Versatzgurt._vorholz]]

## Themen

- [[Gurt am Versatz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Strebe schiebt das Holz vor sich aus dem Gurt hinaus. Es hält mit der
Schubfestigkeit längs der Faser. Der Schub ist dicht am Einschnitt am grössten und
nimmt zum Ende hin ab; der Faktor vor der Festigkeit mindert ihn auf ein Mittel.
