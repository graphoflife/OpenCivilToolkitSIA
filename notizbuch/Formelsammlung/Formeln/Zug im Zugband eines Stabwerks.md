---
erzeugt: 402ea5a5c077
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Zug im Zugband, dazu die Kraft längs»*

$$
T_{Ed} = F_{Ed} \cdot \max\left[\frac{a}{z};\ 0.4\right] + H_{Ed}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $F_{Ed}$ | – | kN | Zwischenwert |
| $a$ | – | mm | [[Hebelarm der Last auf einer Konsole]], [[Hebelarm an einem ausgeklinkten Auflager]] |
| $z$ | – | mm | [[Hebelarm der inneren Kräfte eines Stabwerks]] |
| $H_{Ed}$ | – | kN | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  T_{Ed} &= F_{Ed} \cdot \max\left[\frac{a}{z};\ 0.4\right] + H_{Ed} \\
  &= 250\,\mathrm{kN} \cdot \max\left[\frac{196.3\,\mathrm{mm}}{335.9\,\mathrm{mm}};\ 0.4\right] + 50\,\mathrm{kN} \\
  &= 196.1\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_stabwerk#Zugbandzug.im_stabwerk|Zugbandzug.im_stabwerk]]

## Themen

- [[Zugband]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Oben hält das Zugband die Strebe: sein Zug ist die waagrechte Seite ihres
Drucks, F · a/z. Die Kraft H zieht zusätzlich. Bei einer sehr steilen Strebe
gäbe das Modell fast keinen Zug; ein kleiner Fehler im Hebelarm zählte dann
viel. Darum gilt mindestens ein Zug von 0.4 · F.
