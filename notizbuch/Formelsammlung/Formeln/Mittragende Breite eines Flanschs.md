---
erzeugt: 1e11bf024019
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 4.6.2.1, Figur 10"
---
> [!info] Normstelle
> SIA 263:2013, 4.6.2.1, Figur 10

*In der Herleitung: «Breite, auf der der Flansch des Trägers mitträgt»*

$$
b_{f} = \min\left[t_{w,S} + 10 \cdot t_{f,S};\ b_T;\ b_{St}\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $t_{w,S}$ | – | mm | Zwischenwert |
| $t_{f,S}$ | – | mm | Zwischenwert |
| $b_T$ | – | mm | Zwischenwert |
| $b_{St}$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  b_{f} &= \min\left[t_{w,S} + 10 \cdot t_{f,S};\ b_T;\ b_{St}\right] \\
  &= \min\left[6.5\,\mathrm{mm} + 10 \cdot 10\,\mathrm{mm};\ 150\,\mathrm{mm};\ 200\,\mathrm{mm}\right] \\
  &= 106.5\,\mathrm{mm}
\end{aligned}
$$

## Gebraucht von

- [[Krafteinleitung im Flansch eines Trägers]]

## Im Code

- [[opencivil.verbindungen.arten.rahmenknoten#Rahmenknoten._stelle_schreiben|Rahmenknoten._stelle_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Dieselbe Verteilung wie im Steg der Stütze, um 90° gedreht: vor dem Steg hält
die Stütze dagegen, je fünf Flanschdicken auf jeder Seite kommen dazu. Breiter
als eines der beiden Profile geht es nicht.
