---
erzeugt: 669cca4cdefe
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Was quer an der Wand zieht oder drückt, die Momente als gleich grosse Kräfte»*

$$
F_{Ed} = N_{Ed} + \frac{6 \cdot M_{\ell,Ed}}{\ell} + \frac{2 \cdot M_{s,Ed}}{b_1}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $N_{Ed}$ | – | kN | Zwischenwert |
| $M_{\ell,Ed}$ | – | kNm | Zwischenwert |
| $\ell$ | – | mm | Zwischenwert |
| $M_{s,Ed}$ | – | kNm | Zwischenwert |
| $b_1$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
F_{Ed} = N_{Ed} + \frac{6 \cdot M_{\ell,Ed}}{\ell} + \frac{2 \cdot M_{s,Ed}}{b_1} = 8\,\mathrm{kN} + \frac{6 \cdot 1.8\,\mathrm{kNm}}{200\,\mathrm{mm}} + \frac{2 \cdot 0\,\mathrm{kNm}}{180\,\mathrm{mm}} = 62\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_frei#Freieeinleitung|Freieeinleitung._biegung]]

## Themen

- [[Wand hinter einem Blech]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Wand spürt die Kraft quer zu ihr und zwei Momente. Jedes Moment wird in eine
Kraft verwandelt, die am stärksten Ende gleich viel bewirkt, als wirkte sie auf
der ganzen Länge. So genügt eine einzige Formel für die Fliesslinien.
