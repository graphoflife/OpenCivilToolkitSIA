---
erzeugt: 6fdb4d820370
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Querkraftbewehrungsgehalt»*

$$
\rho_w = \frac{A_{\varnothing,V} \cdot n_{V,y}}{s_{V,x} \cdot b}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $A_{\varnothing,V}$ | Querschnitt eines Bügelschenkels | mm² | [[Querschnitt eines Bügelschenkels]] |
| $n_{V,y}$ | Bügelzahl über die betrachtete Breite | – | Vorgabe |
| $s_{V,x}$ | Bügelteilung in x-Richtung | mm | Vorgabe |
| $b$ | Betrachtete Breite (x) | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\rho_w = \frac{A_{\varnothing,V} \cdot n_{V,y}}{s_{V,x} \cdot b} = \frac{50.3\,\mathrm{mm}^{2} \cdot 5}{200\,\mathrm{mm} \cdot 1000\,\mathrm{mm}} = 0.126\,\%
$$

## Im Code

- [[opencivil.nachweis.konstruktive_regeln#KonstruktiveRegeln._buegelgehalt|KonstruktiveRegeln._buegelgehalt]]

## Themen

- [[Konstruktive Regeln]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Gehalt einer Querkraftbewehrung ist ihr Stahlquerschnitt je Fläche der
Platte im Grundriss: ein Bügelschenkel $A_{\varnothing,V}$ je Masche
$s_{V,x} \cdot s_{V,y}$. Steht in y statt der Teilung die Bügelzahl über
die betrachtete Breite, gilt $s_{V,y} = b / n_{V,y}$ – wie im Nachweis der
[[Querkraft]]. Verglichen wird er mit dem
[[Kleinster Querkraftbewehrungsgehalt|kleinsten Gehalt]].
