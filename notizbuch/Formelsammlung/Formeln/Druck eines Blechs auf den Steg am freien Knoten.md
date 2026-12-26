---
erzeugt: 3a9d04807722
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Der grösste Druck, als wäre er auf der ganzen Länge so gross»*

$$
F_{Ed} = \frac{6 \cdot M_{\ell,Ed}}{b_w} - N_{Ed}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $M_{\ell,Ed}$ | – | kNm | Zwischenwert |
| $b_w$ | – | mm | Zwischenwert |
| $N_{Ed}$ | – | kN | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
F_{Ed} = \frac{6 \cdot M_{\ell,Ed}}{b_w} - N_{Ed} = \frac{6 \cdot 0\,\mathrm{kNm}}{335\,\mathrm{mm}} - \left(-150\,\mathrm{kN}\right) = 150\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_frei#Freieeinleitung|Freieeinleitung._ausweichen]]

## Themen

- [[Wand hinter einem Blech]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ob ein Steg ausweicht, sagt die Norm für eine Kraft, die auf ihrer ganzen Länge
gleich drückt. Kommt ein Moment dazu, ist der Druck am einen Ende grösser. Die
Formel rechnet ihn um: als drückte überall so viel wie am stärksten Ende.
