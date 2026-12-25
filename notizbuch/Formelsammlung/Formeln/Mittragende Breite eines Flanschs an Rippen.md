---
erzeugt: 596a3f81c605
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Breite, auf der der Flansch des Trägers mitträgt, von den Rippen gehalten»*

$$
b_{f,o} = \min\left[t_{w,S} + 2 \cdot b_R + 10 \cdot t_{f,S};\ b_T;\ b_{St}\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $t_{w,S}$ | – | mm | Zwischenwert |
| $b_R$ | Breite einer Rippe, ab dem Steg der Stütze | mm | Vorgabe |
| $t_{f,S}$ | – | mm | Zwischenwert |
| $b_T$ | – | mm | Zwischenwert |
| $b_{St}$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  b_{f,o} &= \min\left[t_{w,S} + 2 \cdot b_R + 10 \cdot t_{f,S};\ b_T;\ b_{St}\right] \\
  &= \min\left[6.5\,\mathrm{mm} + 2 \cdot 90\,\mathrm{mm} + 10 \cdot 10\,\mathrm{mm};\ 150\,\mathrm{mm};\ 200\,\mathrm{mm}\right] \\
  &= 150\,\mathrm{mm}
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

Rippen halten den Flansch der Stütze auch neben dem Steg. Der Streifen reicht
darum von der einen Rippe bis zur anderen und noch je fünf Flanschdicken weiter;
meist ist das der ganze Träger.
