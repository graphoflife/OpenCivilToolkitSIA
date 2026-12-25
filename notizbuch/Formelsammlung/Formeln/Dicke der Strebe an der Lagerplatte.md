---
erzeugt: f22c11c504ff
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Dicke der Strebe an der Lagerplatte, das Zugband in der Mitte des Knotens»*

$$
w_S = l_P \cdot \sin \theta + 2 \cdot \left(h - d\right) \cdot \cos \theta
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $l_P$ | Länge der Lagerplatte, in der Richtung der Konsole | mm | Vorgabe |
| $\theta$ | – | ° | [[Winkel der Strebe eines Stabwerks]] |
| $h$ | Höhe der Konsole an der Stütze | mm | Vorgabe |
| $d$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  w_S &= l_P \cdot \sin \theta + 2 \cdot \left(h - d\right) \cdot \cos \theta \\
  &= 150\,\mathrm{mm} \cdot \sin 59.7{}^{\circ} + 2 \cdot \left(400\,\mathrm{mm} - 358\,\mathrm{mm}\right) \cdot \cos 59.7{}^{\circ} \\
  &= 171.9\,\mathrm{mm}
\end{aligned}
$$

## Gebraucht von

- [[Druckwiderstand der Strebe eines Stabwerks]]

## Im Code

- [[opencivil.verbindungen.nachweise_stabwerk#Strebe.im_stabwerk|Strebe.im_stabwerk]]

## Themen

- [[Schräge Strebe]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Oben beginnt die Strebe unter der Lagerplatte. Senkrecht zu ihr gemessen gibt
die Platte l_P · sin θ, dazu kommt die Höhe des Knotens: das Zugband liegt in
seiner Mitte, er ist also doppelt so hoch wie der Abstand der Stäbe vom oberen
Rand.
