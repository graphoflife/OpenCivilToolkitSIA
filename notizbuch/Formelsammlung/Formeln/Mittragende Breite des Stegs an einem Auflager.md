---
erzeugt: 3f19baeeca0f
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 4.6.2.1, Figur 10"
---
> [!info] Normstelle
> SIA 263:2013, 4.6.2.1, Figur 10

*In der Herleitung: «Breite, auf der der Steg mitträgt, bis zum Ende des Trägers»*

$$
b_w = l_{eff} + 5 \cdot t_f + \min\left[5 \cdot t_f;\ l_p - l_{eff} + ü\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $l_{eff}$ | – | mm | [[Wirksame Länge einer Lagerplatte]] |
| $t_f$ | – | mm | Zwischenwert |
| $l_p$ | Länge der Lagerplatte, längs des Trägers | mm | Vorgabe |
| $ü$ | Wie weit der Träger hinter der Lagerplatte weitergeht | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  b_w &= l_{eff} + 5 \cdot t_f + \min\left[5 \cdot t_f;\ l_p - l_{eff} + ü\right] \\
  &= 100\,\mathrm{mm} + 5 \cdot 10.7\,\mathrm{mm} + \min\left[5 \cdot 10.7\,\mathrm{mm};\ 150\,\mathrm{mm} - 100\,\mathrm{mm} + 0\,\mathrm{mm}\right] \\
  &= 203.5\,\mathrm{mm}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.arten.stahlauflager#Stahlauflager|Stahlauflager._steg_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Durch Flansch und Ausrundung breitet sich die Kraft unter 1 : 2.5 aus, auf jeder
Seite 5 · t_f, wie es die Norm für eine Einzellast nimmt. Auf der Seite, wo der
Träger aufhört, reicht der Steg nur bis zu seinem Ende.
