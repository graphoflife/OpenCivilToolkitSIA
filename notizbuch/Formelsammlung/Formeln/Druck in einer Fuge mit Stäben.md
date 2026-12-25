---
erzeugt: 5bb8c080b0ed
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.3.4.3.2, (54), Tabelle 11"
---
> [!info] Normstelle
> SIA 262:2025, 4.3.4.3.2, (54), Tabelle 11

*In der Herleitung: «Was die Fuge zusammendrückt: der Druck, und was die Stäbe noch übrig haben»*

$$
F_c = \max\left[0;\ P_{Ed}\right] + A_s \cdot f_{s,F} - Z_{Ed}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $P_{Ed}$ | – | kN | [[Druck aus der Normalkraft]] |
| $A_s$ | – | mm² | [[Stahlquerschnitt zweier Lagen]] |
| $f_{s,F}$ | – | N/mm² | [[Zugfestigkeit der Stäbe in einer Fuge]] |
| $Z_{Ed}$ | – | kN | [[Zug der Stäbe aus Moment und Normalkraft in einer Fuge]], Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  F_c &= \max\left[0;\ P_{Ed}\right] + A_s \cdot f_{s,F} - Z_{Ed} \\
  &= \max\left[0;\ 150\,\mathrm{kN}\right] + 1508\,\mathrm{mm}^{2} \cdot 348\,\mathrm{N}/\mathrm{mm}^{2} - 91.7\,\mathrm{kN} \\
  &= 582.8\,\mathrm{kN}
\end{aligned}
$$

## Gebraucht von

- [[Schubwiderstand einer Fuge mit Stäben]]

## Im Code

- [[opencivil.verbindungen.nachweise_fuge#Fugenschub._druck|Fugenschub._druck]]

## Themen

- [[Schub in der Fuge]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Reibung braucht Druck. Er kommt von der Last und von den Stäben: gleitet die Fuge,
so öffnet sie sich ein wenig, weil sie rau ist, und spannt die Stäbe. Was die Stäbe
schon für Moment oder Zug brauchen, steht dafür nicht mehr zur Verfügung.
