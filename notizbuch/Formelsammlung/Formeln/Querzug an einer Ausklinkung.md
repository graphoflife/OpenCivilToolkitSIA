---
erzeugt: aa88af384f6b
art: formel
tags: [formel]
normstelle: "SIA 265:2012, Anhang D.3, (141)"
---
> [!info] Normstelle
> SIA 265:2012, Anhang D.3, (141)

*In der Herleitung: «Was die Verstärkung quer zur Faser halten muss»*

$$
F_{t,90,Ed} = 1.3 \cdot \left[3 \cdot \left(\frac{\Delta h}{h}\right)^{2} - 2 \cdot \left(\frac{\Delta h}{h}\right)^{3}\right] \cdot V_{Ed}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\Delta h$ | Tiefe der Ausklinkung | mm | Vorgabe |
| $h$ | Höhe des Trägers | mm | Vorgabe |
| $V_{Ed}$ | – | kN | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  F_{t,90,Ed} &= 1.3 \cdot \left[3 \cdot \left(\frac{\Delta h}{h}\right)^{2} - 2 \cdot \left(\frac{\Delta h}{h}\right)^{3}\right] \cdot V_{Ed} \\
  &= 1.3 \cdot \left[3 \cdot \left(\frac{80\,\mathrm{mm}}{240\,\mathrm{mm}}\right)^{2} - 2 \cdot \left(\frac{80\,\mathrm{mm}}{240\,\mathrm{mm}}\right)^{3}\right] \cdot 25\,\mathrm{kN} \\
  &= 8.43\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_druck#Kerbschub|Kerbschub._verstaerkung]]

## Themen

- [[Querkraft an der Ausklinkung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

So viel der Auflagerkraft muss hinauf in den ganzen Träger, statt ihn an der Ecke
aufzureissen: der Anteil des Schubs, der unterhalb der Ecke läge. Der Faktor 1.3
deckt, dass sich der Zug dicht an der Ecke häuft.
